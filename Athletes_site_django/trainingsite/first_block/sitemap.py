from django.contrib.sitemaps import Sitemap

from first_block.models import Athletes


class PostSiteMap(Sitemap):
    changefreq = "monthly"
    priority = 0.9
    def items(self):
        return Athletes.published.all()
    def lastmod(self, obj):
        return obj.update_date