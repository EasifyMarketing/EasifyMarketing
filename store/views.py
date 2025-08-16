from django.shortcuts import render, get_object_or_404
from .models import Category, Product, Blog, StaticPage

def home(request):
    featured_products = Product.objects.filter(status='active').order_by('-created_at')[:4]
    categories = Category.objects.all()
    context = {
        'featured_products': featured_products,
        'categories': categories,
    }
    return render(request, 'store/home.html', context)

def product_list(request, category_slug):
    category = get_object_or_404(Category, slug=category_slug)
    products = Product.objects.filter(category=category, status='active')
    categories = Category.objects.all()
    context = {
        'category': category,
        'products': products,
        'categories': categories,
    }
    return render(request, 'store/product_list.html', context)

def product_detail(request, product_slug):
    product = get_object_or_404(Product, slug=product_slug, status='active')
    categories = Category.objects.all()

    image_urls = [request.build_absolute_uri(image.image.url) for image in product.images.all()]
    product_url = request.build_absolute_uri(product.get_absolute_url())

    context = {
        'product': product,
        'categories': categories,
        'image_urls': image_urls,
        'product_url': product_url,
    }
    return render(request, 'store/product_detail.html', context)

def blog_list(request):
    blogs = Blog.objects.order_by('-published_at')
    categories = Category.objects.all()
    context = {
        'blogs': blogs,
        'categories': categories,
    }
    return render(request, 'store/blog_list.html', context)

def blog_detail(request, blog_slug):
    blog = get_object_or_404(Blog, slug=blog_slug)
    categories = Category.objects.all()
    context = {
        'blog': blog,
        'categories': categories,
    }
    return render(request, 'store/blog_detail.html', context)

def static_page(request, page_slug):
    page = get_object_or_404(StaticPage, slug=page_slug)
    categories = Category.objects.all()
    context = {
        'page': page,
        'categories': categories,
    }
    return render(request, 'store/static_page.html', context)
