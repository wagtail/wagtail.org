from django.utils.text import slugify

import factory

from wagtailio.taxonomy.models import Category


class CategoryFactory(factory.django.DjangoModelFactory):
    title = factory.Sequence(lambda n: f"Category {n}")
    slug = factory.LazyAttribute(lambda category: slugify(category.title))

    class Meta:
        model = Category
