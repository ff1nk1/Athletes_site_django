from django import template
from django.db.models import Count

import first_block.views as views
from first_block.models import Categories

register = template.Library()

@register.inclusion_tag('athlets/list_categories.html')
def categories(cat_selected=0):
    cats = Categories.objects.annotate(total=Count('cat')).filter(total__gt=0)
    return {'cats':cats, 'cat_selected':cat_selected}