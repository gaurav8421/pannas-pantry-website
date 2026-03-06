import uuid
from datetime import timedelta
from decimal import Decimal
from random import randint

from django.contrib import messages
from django.contrib.auth import login, logout
from django.conf import settings
from django.contrib.auth.decorators import login_required
from django.contrib.auth import get_user_model
from django.contrib.auth.forms import AuthenticationForm
from django.core.mail import send_mail
from django.db.models import Q
from django.http import HttpResponseNotAllowed
from django.shortcuts import get_object_or_404, redirect, render
from django.utils import timezone

from .forms import SignUpForm
from .models import BlogPost, EmailVerificationOTP, Order, OrderItem, Payment, Product, ProductReview


User = get_user_model()


def _get_cart(session):
    cart = session.get("cart", {})
    if not isinstance(cart, dict):
        cart = {}
    return cart


def _set_cart(session, cart):
    session["cart"] = cart
    session.modified = True


def _cart_summary(request):
    cart = _get_cart(request.session)
    product_ids = [int(key) for key in cart.keys() if str(key).isdigit()]
    products = Product.objects.filter(id__in=product_ids, is_published=True)
    product_map = {product.id: product for product in products}

    items = []
    subtotal = Decimal("0.00")
    item_count = 0

    for product_id_str, qty in cart.items():
        if not str(product_id_str).isdigit():
            continue
        product_id = int(product_id_str)
        product = product_map.get(product_id)
        if not product:
            continue

        quantity = max(1, int(qty))
        line_total = product.price * quantity
        subtotal += line_total
        item_count += quantity
        items.append({"product": product, "quantity": quantity, "line_total": line_total})

    shipping_fee = Decimal("0.00") if subtotal >= Decimal("250.00") else Decimal("15.00")
    total = subtotal + shipping_fee
    return {
        "items": items,
        "item_count": item_count,
        "subtotal": subtotal,
        "shipping_fee": shipping_fee,
        "total": total,
    }


def _base_context(request):
    return {"cart_count": _cart_summary(request)["item_count"]}


def _create_and_send_signup_otp(user):
    code = f"{randint(100000, 999999)}"
    EmailVerificationOTP.objects.filter(user=user, purpose="signup", is_used=False).update(is_used=True)
    otp = EmailVerificationOTP.objects.create(
        user=user,
        purpose="signup",
        code=code,
        expires_at=timezone.now() + timedelta(minutes=10),
    )
    send_mail(
        subject="Your Panna's Pantry verification code",
        message=(
            f"Hi {user.username},\n\n"
            f"Your OTP code is: {otp.code}\n"
            "This code will expire in 10 minutes.\n\n"
            "If you did not request this, please ignore this email."
        ),
        from_email=None,
        recipient_list=[user.email],
        fail_silently=False,
    )
    return otp


def signup_view(request):
    if request.user.is_authenticated:
        return redirect("account")

    form = SignUpForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        user = form.save(commit=False)
        user.email = form.cleaned_data["email"]
        user.first_name = form.cleaned_data.get("first_name", "")
        user.last_name = form.cleaned_data.get("last_name", "")
        user.is_active = not settings.ENABLE_EMAIL_OTP_VERIFICATION
        user.save()
        if settings.ENABLE_EMAIL_OTP_VERIFICATION:
            _create_and_send_signup_otp(user)
            request.session["pending_verification_user_id"] = user.id
            messages.success(request, "We sent a verification OTP to your email.")
            return redirect("verify_email_otp")

        login(request, user)
        messages.success(request, "Account created successfully.")
        return redirect("account")

    return render(request, "main/signup.html", {"form": form, **_base_context(request)})


def login_view(request):
    if request.user.is_authenticated:
        return redirect("account")

    next_url = request.GET.get("next") or request.POST.get("next") or "account"
    form = AuthenticationForm(request, data=request.POST or None)

    if request.method == "POST":
        username = request.POST.get("username", "").strip()
        if username:
            user = User.objects.filter(username=username).first()
            if user and not user.is_active:
                if settings.ENABLE_EMAIL_OTP_VERIFICATION:
                    request.session["pending_verification_user_id"] = user.id
                    messages.error(request, "Your account is not verified. Please verify with OTP.")
                    return redirect("verify_email_otp")
                user.is_active = True
                user.save(update_fields=["is_active"])

        if form.is_valid():
            login(request, form.get_user())
            messages.success(request, "Welcome back.")
            return redirect(next_url)

    return render(
        request,
        "main/login.html",
        {"form": form, "next": next_url, **_base_context(request)},
    )


def verify_email_otp_view(request):
    if not settings.ENABLE_EMAIL_OTP_VERIFICATION:
        messages.info(request, "Email OTP verification is currently disabled.")
        return redirect("signup")

    if request.user.is_authenticated:
        return redirect("account")

    user_id = request.session.get("pending_verification_user_id")
    if not user_id:
        messages.error(request, "No pending verification found. Please sign up first.")
        return redirect("signup")

    user = get_object_or_404(User, id=user_id)
    if user.is_active:
        login(request, user)
        return redirect("account")

    if request.method == "POST":
        entered_code = request.POST.get("otp", "").strip()
        otp = (
            EmailVerificationOTP.objects.filter(
                user=user,
                purpose="signup",
                is_used=False,
            )
            .order_by("-created_at")
            .first()
        )

        if not otp:
            messages.error(request, "No OTP found. Please resend OTP.")
        elif timezone.now() > otp.expires_at:
            messages.error(request, "OTP expired. Please resend OTP.")
        elif otp.code != entered_code:
            messages.error(request, "Invalid OTP. Please try again.")
        else:
            otp.is_used = True
            otp.save(update_fields=["is_used"])
            user.is_active = True
            user.save(update_fields=["is_active"])
            request.session.pop("pending_verification_user_id", None)
            login(request, user)
            messages.success(request, "Email verified successfully.")
            return redirect("account")

    return render(request, "main/verify_otp.html", {"email": user.email, **_base_context(request)})


def resend_email_otp_view(request):
    if not settings.ENABLE_EMAIL_OTP_VERIFICATION:
        messages.info(request, "Email OTP verification is currently disabled.")
        return redirect("signup")

    if request.method != "POST":
        return HttpResponseNotAllowed(["POST"])

    user_id = request.session.get("pending_verification_user_id")
    if not user_id:
        messages.error(request, "No pending verification found.")
        return redirect("signup")

    user = get_object_or_404(User, id=user_id)
    if user.is_active:
        messages.info(request, "Account already verified. Please login.")
        return redirect("login")

    _create_and_send_signup_otp(user)
    messages.success(request, "A new OTP has been sent to your email.")
    return redirect("verify_email_otp")


def logout_view(request):
    if request.method not in ["GET", "POST"]:
        return HttpResponseNotAllowed(["GET", "POST"])

    logout(request)
    messages.info(request, "You have been logged out.")
    return redirect("home")


@login_required(login_url="login")
def account_dashboard(request):
    orders = request.user.orders.all()
    return render(request, "main/account.html", {"orders": orders, **_base_context(request)})


def home(request):
    query = request.GET.get("q", "").strip()
    products = Product.objects.filter(is_published=True)
    if query:
        products = products.filter(
            Q(name__icontains=query)
            | Q(category__icontains=query)
            | Q(brand__icontains=query)
            | Q(tags__icontains=query)
            | Q(short_description__icontains=query)
        )

    featured_products = products.filter(is_featured=True)[:6]
    if not featured_products:
        featured_products = products[:6]

    context = {
        "products": featured_products,
        "query": query,
        **_base_context(request),
    }
    return render(request, "main/home.html", context)


def about(request):
    post = (
        BlogPost.objects.filter(
            slug="who-we-are-the-heart-behind-pannas-pantry",
            is_published=True,
        ).first()
    )
    if post is None:
        post = BlogPost.objects.filter(is_published=True).first()
    return render(request, "main/about.html", {"post": post, **_base_context(request)})


def product_detail(request, slug):
    product = get_object_or_404(Product, slug=slug, is_published=True)

    if request.method == "POST":
        reviewer_name = request.POST.get("reviewer_name", "").strip()
        reviewer_email = request.POST.get("reviewer_email", "").strip()
        title = request.POST.get("title", "").strip()
        comment = request.POST.get("comment", "").strip()
        rating_raw = request.POST.get("rating", "")

        if request.user.is_authenticated:
            if not reviewer_name:
                reviewer_name = request.user.get_full_name() or request.user.username
            if not reviewer_email:
                reviewer_email = request.user.email

        try:
            rating = int(rating_raw)
        except (TypeError, ValueError):
            rating = 0

        if not reviewer_name or not comment or rating not in [1, 2, 3, 4, 5]:
            messages.error(request, "Please add your name, rating (1-5), and review comment.")
        else:
            ProductReview.objects.create(
                product=product,
                reviewer_name=reviewer_name,
                reviewer_email=reviewer_email,
                rating=rating,
                title=title,
                comment=comment,
                is_approved=True,
            )
            messages.success(request, "Thank you. Your review has been added.")
            return redirect("product_detail", slug=product.slug)

    reviews = product.reviews.filter(is_approved=True)
    context = {
        "product": product,
        "reviews": reviews,
        **_base_context(request),
    }
    return render(request, "main/product_detail.html", context)


def cart_view(request):
    summary = _cart_summary(request)
    return render(request, "main/cart.html", {**summary, "cart_count": summary["item_count"]})


def add_to_cart(request, product_id):
    if request.method != "POST":
        return HttpResponseNotAllowed(["POST"])

    product = get_object_or_404(Product, id=product_id, is_published=True)
    quantity_raw = request.POST.get("quantity", "1")

    try:
        quantity = max(1, int(quantity_raw))
    except ValueError:
        quantity = 1

    cart = _get_cart(request.session)
    current_qty = int(cart.get(str(product.id), 0))
    requested_qty = current_qty + quantity

    if not product.allow_backorder and product.quantity > 0:
        requested_qty = min(requested_qty, product.quantity)
    elif not product.allow_backorder and product.quantity == 0:
        messages.error(request, "This product is currently out of stock.")
        return redirect(request.POST.get("next") or "home")

    cart[str(product.id)] = requested_qty
    _set_cart(request.session, cart)

    if not product.allow_backorder and requested_qty < current_qty + quantity:
        messages.warning(request, "Added maximum available quantity for this product.")
    else:
        messages.success(request, f"{product.name} added to bag.")

    return redirect(request.POST.get("next") or "cart")


def update_cart_item(request, product_id):
    if request.method != "POST":
        return HttpResponseNotAllowed(["POST"])

    product = get_object_or_404(Product, id=product_id, is_published=True)
    cart = _get_cart(request.session)
    quantity_raw = request.POST.get("quantity", "1")

    try:
        quantity = int(quantity_raw)
    except ValueError:
        quantity = 1

    if quantity <= 0:
        cart.pop(str(product.id), None)
        messages.info(request, f"{product.name} removed from bag.")
    else:
        if not product.allow_backorder:
            quantity = min(quantity, product.quantity)
        cart[str(product.id)] = quantity
        messages.success(request, "Bag updated.")

    _set_cart(request.session, cart)
    return redirect("cart")


def remove_cart_item(request, product_id):
    if request.method != "POST":
        return HttpResponseNotAllowed(["POST"])

    product = get_object_or_404(Product, id=product_id, is_published=True)
    cart = _get_cart(request.session)
    cart.pop(str(product.id), None)
    _set_cart(request.session, cart)
    messages.info(request, f"{product.name} removed from bag.")
    return redirect("cart")


@login_required(login_url="login")
def checkout(request):
    summary = _cart_summary(request)
    if not summary["items"]:
        messages.info(request, "Your bag is empty. Add products before checkout.")
        return redirect("home")

    form_defaults = {
        "first_name": request.user.first_name,
        "last_name": request.user.last_name,
        "email": request.user.email,
        "country": "India",
    }

    if request.method == "POST":
        first_name = request.POST.get("first_name", "").strip()
        last_name = request.POST.get("last_name", "").strip()
        email = request.POST.get("email", "").strip()
        phone = request.POST.get("phone", "").strip()
        address_line_1 = request.POST.get("address_line_1", "").strip()
        address_line_2 = request.POST.get("address_line_2", "").strip()
        city = request.POST.get("city", "").strip()
        state = request.POST.get("state", "").strip()
        postal_code = request.POST.get("postal_code", "").strip()
        country = request.POST.get("country", "").strip()
        notes = request.POST.get("notes", "").strip()
        payment_method = request.POST.get("payment_method", "card").strip()

        required_values = [first_name, last_name, email, phone, address_line_1, city, state, postal_code, country]
        if not all(required_values):
            messages.error(request, "Please fill all required checkout fields.")
            return render(
                request,
                "main/checkout.html",
                {
                    **summary,
                    **_base_context(request),
                    "form_data": request.POST,
                },
            )

        order_number = f"PP{timezone.now():%Y%m%d}{randint(100000, 999999)}"
        payment_status = "paid" if payment_method in ["card", "upi", "netbanking"] else "unpaid"
        order_status = "confirmed" if payment_status == "paid" else "pending"

        order = Order.objects.create(
            order_number=order_number,
            user=request.user,
            first_name=first_name,
            last_name=last_name,
            email=email,
            phone=phone,
            address_line_1=address_line_1,
            address_line_2=address_line_2,
            city=city,
            state=state,
            postal_code=postal_code,
            country=country,
            notes=notes,
            subtotal=summary["subtotal"],
            shipping_fee=summary["shipping_fee"],
            total=summary["total"],
            status=order_status,
            payment_status=payment_status,
        )

        for item in summary["items"]:
            product = item["product"]
            quantity = item["quantity"]

            OrderItem.objects.create(
                order=order,
                product=product,
                product_name=product.name,
                sku=product.sku,
                unit_price=product.price,
                quantity=quantity,
                line_total=item["line_total"],
            )

            if not product.allow_backorder and product.quantity >= quantity:
                product.quantity -= quantity
                if product.quantity == 0:
                    product.stock_status = "out_of_stock"
                elif product.quantity <= product.low_stock_threshold:
                    product.stock_status = "low_stock"
                product.save(update_fields=["quantity", "stock_status", "updated_at"])

        gateway_status = "success" if payment_method in ["card", "upi", "netbanking"] else "pending"
        Payment.objects.create(
            order=order,
            payment_method=payment_method,
            payment_status=gateway_status,
            transaction_id=uuid.uuid4().hex[:14].upper(),
            amount=summary["total"],
            paid_at=timezone.now() if gateway_status == "success" else None,
        )

        _set_cart(request.session, {})
        messages.success(request, "Order placed successfully.")
        return redirect("order_success", order_number=order.order_number)

    return render(
        request,
        "main/checkout.html",
        {
            **summary,
            **_base_context(request),
            "form_data": form_defaults,
        },
    )


@login_required(login_url="login")
def order_success(request, order_number):
    queryset = Order.objects.filter(order_number=order_number)
    if not request.user.is_staff:
        queryset = queryset.filter(user=request.user)
    order = get_object_or_404(queryset)
    return render(request, "main/order_success.html", {"order": order, **_base_context(request)})


@login_required(login_url="login")
def cancel_order(request, order_number):
    if request.method != "POST":
        return HttpResponseNotAllowed(["POST"])

    order = get_object_or_404(Order, order_number=order_number, user=request.user)
    if order.status in ["pending", "confirmed"]:
        order.status = "cancelled"
        order.save(update_fields=["status", "updated_at"])
        messages.success(request, "Order cancelled successfully.")
    else:
        messages.error(request, "This order cannot be cancelled.")

    return redirect("account")
