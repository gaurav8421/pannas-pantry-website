from datetime import date
from django.db import migrations


def create_who_we_are_post(apps, schema_editor):
    BlogPost = apps.get_model('main', 'BlogPost')
    BlogPost.objects.update_or_create(
        slug='who-we-are-the-heart-behind-pannas-pantry',
        defaults={
            'title': 'Who We Are: The Heart Behind Panna\'s Pantry',
            'published_date': date(2025, 11, 10),
            'summary': (
                "Welcome to Panna's Pantry - a colorful corner where heritage meets sustainability, "
                "and fashion finds a new life."
            ),
            'content': (
                "We're more than just a boutique or an online closet. Panna's Pantry was born out of a simple thought: "
                "why should something so beautiful only be worn once?\n\n"
                "Every South Asian woman knows the feeling - the excitement of choosing that perfect lehenga, saree, "
                "or sharara for a wedding or festival, and then watching it hang in the back of the closet, waiting "
                "for a special moment that may never come again. These pieces carry history, craftsmanship, and emotion. "
                "They deserve more than just one outing - they deserve to shine again.\n\n"
                "Sustainability with Soul\n\n"
                "At Panna's Pantry, we believe fashion should be circular, not disposable. Our platform brings together "
                "preloved and new South Asian designer pieces - thoughtfully curated so that you can shop sustainably, "
                "without compromising on style or authenticity.\n\n"
                "By giving these garments a second life, we're helping reduce waste and keep our rich Indian textile "
                "traditions alive. Each handwoven silk, each intricately embroidered dupatta, tells a story of the artisans "
                "who made them - stories that deserve to be celebrated, not forgotten.\n\n"
                "Choosing preloved isn't just about saving money. It's about honoring craftsmanship, supporting sustainable "
                "practices, and celebrating culture in a conscious way.\n\n"
                "Keeping Tradition Alive, One Celebration at a Time\n\n"
                "In Indian culture, clothing isn't just about appearance - it's about identity, ritual, and connection. "
                "Weddings, festivals, pujas - these aren't just events, they're living history. What we wear during these "
                "moments carries symbolic meaning, blessings, and beauty passed down through generations.\n\n"
                "Whether it's the vibrant reds of a bridal lehenga or the soft pastels of a festive anarkali, our wardrobes "
                "are woven with memories and meaning. Panna's Pantry celebrates these traditions - giving every woman "
                "the opportunity to look radiant while also doing good for the planet.\n\n"
                "Affordable, Authentic, and Absolutely Gorgeous\n\n"
                "Designer fashion shouldn't be out of reach. We make it possible to shop consciously and cost-effectively - "
                "offering stunning South Asian outfits that are as kind to your wallet as they are to the earth.\n\n"
                "At Panna's Pantry, you'll find a treasure trove of exquisite pieces ready to be worn again, loved again, "
                "and given new stories to tell.\n\n"
                "Our Mission\n\n"
                "We're on a mission to make sustainable designer fashion aspirational yet attainable, while keeping "
                "the heart of Indian heritage beating strong.\n\n"
                "So come explore, rediscover your style, and fall in love with conscious fashion - one beautiful outfit at a time."
            ),
            'donation_promise': 'For every dress sold we will donate one. That is our promise and how we share our mission with our community.',
            'is_published': True,
        },
    )


def remove_who_we_are_post(apps, schema_editor):
    BlogPost = apps.get_model('main', 'BlogPost')
    BlogPost.objects.filter(slug='who-we-are-the-heart-behind-pannas-pantry').delete()


class Migration(migrations.Migration):

    dependencies = [
        ('main', '0001_initial'),
    ]

    operations = [
        migrations.RunPython(create_who_we_are_post, remove_who_we_are_post),
    ]
