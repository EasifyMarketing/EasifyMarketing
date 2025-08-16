from django.contrib.sitemaps import Sitemap
from django.urls import reverse
from .models import Product, Category, Blog, StaticPage

class StaticViewSitemap(Sitemap):
    priority = 0.5
    changefreq = 'daily'

    def items(self):
        return ['store:home', 'store:blog_list']

    def location(self, item):
        return reverse(item)

class CategorySitemap(Sitemap):
    changefreq = "weekly"
    priority = 0.9

    def items(self):
        return Category.objects.all()

    def location(self, obj):
        return reverse('store:product_list', args=[obj.slug])

class ProductSitemap(Sitemap):
    changefreq = "weekly"
    priority = 0.8

    def items(self):
        return Product.objects.filter(status='active')

    def lastmod(self, obj):
        return obj.updated_at

    def location(self, obj):
        return reverse('store:product_detail', args=[obj.slug])

class BlogSitemap(Sitemap):
    changefreq = "daily"
    priority = 0.7

    def items(self):
        return Blog.objects.all()

    def lastmod(self, obj):
        return obj.published_at

    def location(self, obj):
        return reverse('store:blog_detail', args=[obj.slug])

class StaticPageSitemap(Sitemap):
    changefreq = "monthly"
    priority = 0.5

    def items(self):
        return StaticPage.objects.all()

    def location(self, obj):
        return reverse('store:static_page', args=[obj.slug])
