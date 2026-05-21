from django import template
from django.db.models import Count

import first_block.views as views
from first_block.models import TagPost

register = template.Library()

#@register.inclusion_tag('menu.html')
#def get_menu(current_page=None):
 #   menu = views.menu
 #  return {'menu': menu}

@register.inclusion_tag('athlets/list_tags.html')
def get_tags():
    return {'tags': TagPost.objects.annotate(total=Count('tags')).filter(total__gt=0)}

