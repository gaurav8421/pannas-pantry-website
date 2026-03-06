from django.urls import path
from django.contrib.auth import views as auth_views
from .views import (
    about,
    add_to_cart,
    account_dashboard,
    cancel_order,
    cart_view,
    checkout,
    home,
    login_view,
    order_success,
    product_detail,
    remove_cart_item,
    resend_email_otp_view,
    signup_view,
    update_cart_item,
    verify_email_otp_view,
    logout_view,
)

urlpatterns = [
    path('', home, name='home'),
    path('about/', about, name='about'),
    path('signup/', signup_view, name='signup'),
    path('login/', login_view, name='login'),
    path('logout/', logout_view, name='logout'),
    path('verify-email-otp/', verify_email_otp_view, name='verify_email_otp'),
    path('resend-email-otp/', resend_email_otp_view, name='resend_email_otp'),
    path('account/', account_dashboard, name='account'),
    path('products/<slug:slug>/', product_detail, name='product_detail'),
    path('cart/', cart_view, name='cart'),
    path('cart/add/<int:product_id>/', add_to_cart, name='add_to_cart'),
    path('cart/update/<int:product_id>/', update_cart_item, name='update_cart_item'),
    path('cart/remove/<int:product_id>/', remove_cart_item, name='remove_cart_item'),
    path('checkout/', checkout, name='checkout'),
    path('order-success/<str:order_number>/', order_success, name='order_success'),
    path('account/orders/<str:order_number>/cancel/', cancel_order, name='cancel_order'),
    path(
        "password-reset/",
        auth_views.PasswordResetView.as_view(template_name="main/password_reset_form.html"),
        name="password_reset",
    ),
    path(
        "password-reset/done/",
        auth_views.PasswordResetDoneView.as_view(template_name="main/password_reset_done.html"),
        name="password_reset_done",
    ),
    path(
        "reset/<uidb64>/<token>/",
        auth_views.PasswordResetConfirmView.as_view(template_name="main/password_reset_confirm.html"),
        name="password_reset_confirm",
    ),
    path(
        "reset/done/",
        auth_views.PasswordResetCompleteView.as_view(template_name="main/password_reset_complete.html"),
        name="password_reset_complete",
    ),
]
