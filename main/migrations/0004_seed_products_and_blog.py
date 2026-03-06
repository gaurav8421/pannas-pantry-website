from datetime import date
from django.db import migrations


def seed_products_and_blogs(apps, schema_editor):
    BlogPost = apps.get_model('main', 'BlogPost')
    Product = apps.get_model('main', 'Product')
    ProductImage = apps.get_model('main', 'ProductImage')

    blog_posts = [
        {
            'slug': 'styling-pre-loved-outfits-for-wedding-season',
            'title': 'Styling Pre-Loved Outfits For Wedding Season',
            'published_date': date(2025, 11, 21),
            'summary': 'Smart ways to style one pre-loved statement piece across multiple wedding events.',
            'content': (
                'Wedding season is full of back-to-back events, and repeating one outfit in the same way can feel limiting.\\n\\n'
                'Start with one strong anchor piece, like an embroidered lehenga skirt, and rotate blouses, dupattas, and jewelry across functions. '
                'For haldi, choose lighter styling. For sangeet, add dramatic accessories. For reception, pair with a structured blouse and heels.\\n\\n'
                'Pre-loved designer outfits are perfect for this approach because you can access premium construction and details at better prices. '
                'A single garment can create multiple looks when you style with intention.'
            ),
            'donation_promise': '',
            'is_published': True,
        },
        {
            'slug': 'care-guide-to-keep-occasionwear-beautiful',
            'title': 'Care Guide To Keep Occasionwear Beautiful',
            'published_date': date(2025, 12, 5),
            'summary': 'How to preserve embroidery, sequins, and delicate fabrics for long-term rewear.',
            'content': (
                'Great occasionwear lasts longer with careful storage.\\n\\n'
                'Always air out garments before storing. Use breathable garment covers instead of plastic. '
                'Keep heavy embroidery folded with acid-free tissue to avoid thread stress.\\n\\n'
                'Spot-clean makeup marks quickly and follow fabric-specific dry-clean guidance. '
                'With simple care habits, your favorite outfit stays ready for the next celebration and the next story.'
            ),
            'donation_promise': '',
            'is_published': True,
        },
    ]

    for post in blog_posts:
        BlogPost.objects.update_or_create(slug=post['slug'], defaults=post)

    products = [
        {
            'slug': 'rose-gold-sequin-saree-set',
            'name': 'Rose Gold Sequin Saree Set',
            'sku': 'PP-SAR-001',
            'brand': 'Panna Curated',
            'category': 'saree',
            'condition': 'like_new',
            'size': 'M',
            'color': 'Rose Gold',
            'fabric': 'Georgette',
            'occasion': 'Reception, Cocktail',
            'short_description': 'Shimmer saree with hand-finished sequin border.',
            'description': 'Elegant rose gold saree set with subtle shimmer, ideal for evening functions and reception styling.',
            'style_notes': 'Style with statement earrings and metallic heels.',
            'care_instructions': 'Dry clean only. Store flat with soft tissue layering.',
            'price': '249.00',
            'compare_at_price': '349.00',
            'cost_price': '140.00',
            'currency': 'USD',
            'quantity': 4,
            'low_stock_threshold': 2,
            'stock_status': 'in_stock',
            'allow_backorder': False,
            'is_featured': True,
            'is_published': True,
            'return_eligible': True,
            'shipping_days_min': 2,
            'shipping_days_max': 5,
            'weight_grams': 850,
            'country_of_origin': 'India',
            'tags': 'saree,reception,partywear,sequin',
            'seo_title': 'Rose Gold Sequin Saree Set | Panna\'s Pantry',
            'seo_description': 'Pre-loved rose gold sequin saree set in like-new condition.',
            'images': [
                ('https://images.unsplash.com/photo-1610030469983-98e550d6193c?auto=format&fit=crop&w=1200&q=80', 'Rose gold saree front view', 0, True),
                ('https://images.unsplash.com/photo-1610030469678-95b0f3d90f0c?auto=format&fit=crop&w=1200&q=80', 'Rose gold saree detail', 1, False),
            ],
        },
        {
            'slug': 'blush-embroidered-suit-set',
            'name': 'Blush Embroidered Suit Set',
            'sku': 'PP-SUIT-002',
            'brand': 'Ritu Inspired',
            'category': 'suit_set',
            'condition': 'gently_used',
            'size': 'S',
            'color': 'Blush Pink',
            'fabric': 'Silk Blend',
            'occasion': 'Mehendi, Festive Dinner',
            'short_description': 'Soft blush suit with zari and thread embroidery.',
            'description': 'Classic suit set in blush tones with clean tailoring and festive handwork accents.',
            'style_notes': 'Pair with juttis and kundan studs for a balanced festive look.',
            'care_instructions': 'Gentle dry clean only.',
            'price': '189.00',
            'compare_at_price': '279.00',
            'cost_price': '110.00',
            'currency': 'USD',
            'quantity': 7,
            'low_stock_threshold': 3,
            'stock_status': 'in_stock',
            'allow_backorder': False,
            'is_featured': True,
            'is_published': True,
            'return_eligible': True,
            'shipping_days_min': 2,
            'shipping_days_max': 5,
            'weight_grams': 700,
            'country_of_origin': 'India',
            'tags': 'suit set,mehendi,festive,pink',
            'seo_title': 'Blush Embroidered Suit Set | Panna\'s Pantry',
            'seo_description': 'Pre-loved blush embroidered suit set, curated for festive styling.',
            'images': [
                ('https://images.unsplash.com/photo-1596783074918-c84cb06531ca?auto=format&fit=crop&w=1200&q=80', 'Blush suit set front', 0, True),
                ('https://images.unsplash.com/photo-1596783075035-bebf0a3e5f17?auto=format&fit=crop&w=1200&q=80', 'Blush suit embroidery closeup', 1, False),
            ],
        },
        {
            'slug': 'ivory-sharara-festive-set',
            'name': 'Ivory Sharara Festive Set',
            'sku': 'PP-SHA-003',
            'brand': 'Seema Inspired',
            'category': 'sharara',
            'condition': 'like_new',
            'size': 'L',
            'color': 'Ivory',
            'fabric': 'Organza & Silk',
            'occasion': 'Sangeet, Engagement',
            'short_description': 'Ivory sharara with intricate gota and mirror detailing.',
            'description': 'Refined ivory sharara set with festive detailing and fluid silhouette.',
            'style_notes': 'Add bold bangles and a statement potli for event-ready styling.',
            'care_instructions': 'Dry clean only. Keep in a breathable garment bag.',
            'price': '229.00',
            'compare_at_price': '315.00',
            'cost_price': '150.00',
            'currency': 'USD',
            'quantity': 3,
            'low_stock_threshold': 2,
            'stock_status': 'low_stock',
            'allow_backorder': False,
            'is_featured': False,
            'is_published': True,
            'return_eligible': True,
            'shipping_days_min': 3,
            'shipping_days_max': 6,
            'weight_grams': 980,
            'country_of_origin': 'India',
            'tags': 'sharara,engagement,mirrorwork,ivory',
            'seo_title': 'Ivory Sharara Festive Set | Panna\'s Pantry',
            'seo_description': 'Like-new ivory sharara set with festive mirror and gota work.',
            'images': [
                ('https://images.unsplash.com/photo-1583391733956-6c77a39491d8?auto=format&fit=crop&w=1200&q=80', 'Ivory sharara full look', 0, True),
                ('https://images.unsplash.com/photo-1583391733981-b9f7dd7c8e3e?auto=format&fit=crop&w=1200&q=80', 'Ivory sharara detail', 1, False),
            ],
        },
        {
            'slug': 'wine-evening-gown',
            'name': 'Wine Evening Gown',
            'sku': 'PP-GWN-004',
            'brand': 'Falguni Inspired',
            'category': 'gown',
            'condition': 'new',
            'size': 'S',
            'color': 'Wine',
            'fabric': 'Net & Satin',
            'occasion': 'Cocktail, Reception',
            'short_description': 'Structured wine gown with tonal embellishment.',
            'description': 'Statement evening gown with clean drape and subtle shimmer, designed for spotlight moments.',
            'style_notes': 'Pair with sleek hair and minimal jewelry for editorial finish.',
            'care_instructions': 'Dry clean only. Handle embellishments carefully.',
            'price': '279.00',
            'compare_at_price': '389.00',
            'cost_price': '180.00',
            'currency': 'USD',
            'quantity': 5,
            'low_stock_threshold': 2,
            'stock_status': 'in_stock',
            'allow_backorder': True,
            'is_featured': True,
            'is_published': True,
            'return_eligible': True,
            'shipping_days_min': 2,
            'shipping_days_max': 5,
            'weight_grams': 920,
            'country_of_origin': 'India',
            'tags': 'gown,reception,cocktail,wine',
            'seo_title': 'Wine Evening Gown | Panna\'s Pantry',
            'seo_description': 'New wine evening gown with premium silhouette and embellishment.',
            'images': [
                ('https://images.unsplash.com/photo-1524504388940-b1c1722653e1?auto=format&fit=crop&w=1200&q=80', 'Wine gown front look', 0, True),
                ('https://images.unsplash.com/photo-1496747611176-843222e1e57c?auto=format&fit=crop&w=1200&q=80', 'Wine gown styling look', 1, False),
            ],
        },
    ]

    for entry in products:
        image_rows = entry.pop('images')
        product, _ = Product.objects.update_or_create(slug=entry['slug'], defaults=entry)

        ProductImage.objects.filter(product=product).delete()
        for image_url, alt_text, sort_order, is_primary in image_rows:
            ProductImage.objects.create(
                product=product,
                image_url=image_url,
                alt_text=alt_text,
                sort_order=sort_order,
                is_primary=is_primary,
            )


def unseed_products_and_blogs(apps, schema_editor):
    BlogPost = apps.get_model('main', 'BlogPost')
    Product = apps.get_model('main', 'Product')

    BlogPost.objects.filter(
        slug__in=[
            'styling-pre-loved-outfits-for-wedding-season',
            'care-guide-to-keep-occasionwear-beautiful',
        ]
    ).delete()

    Product.objects.filter(
        slug__in=[
            'rose-gold-sequin-saree-set',
            'blush-embroidered-suit-set',
            'ivory-sharara-festive-set',
            'wine-evening-gown',
        ]
    ).delete()


class Migration(migrations.Migration):

    dependencies = [
        ('main', '0003_product_productimage'),
    ]

    operations = [
        migrations.RunPython(seed_products_and_blogs, unseed_products_and_blogs),
    ]
