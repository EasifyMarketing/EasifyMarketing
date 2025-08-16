from django.urls import path
from . import views

app_name = 'store'

urlpatterns = [
    path('', views.home, name='home'),
    path('category/<slug:category_slug>/', views.product_list, name='product_list'),
    path('product/<slug:product_slug>/', views.product_detail, name='product_detail'),
    path('blog/', views.blog_list, name='blog_list'),
    path('blog/<slug:blog_slug>/', views.blog_detail, name='blog_detail'),
    path('<slug:page_slug>/', views.static_page, name='static_page'),
]
