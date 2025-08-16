from django.test import TestCase
from django.urls import reverse
from .models import Category, Product

class StoreViewsTestCase(TestCase):
    def setUp(self):
        self.category = Category.objects.create(name='Test Category', slug='test-category')
        self.product = Product.objects.create(
            category=self.category,
            name='Test Product',
            slug='test-product',
            description='Test description',
            specifications='Test specs'
        )

    def test_home_view(self):
        response = self.client.get(reverse('store:home'))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'store/home.html')

    def test_product_list_view(self):
        response = self.client.get(reverse('store:product_list', args=['test-category']))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'store/product_list.html')

    def test_product_detail_view(self):
        response = self.client.get(reverse('store:product_detail', args=['test-product']))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'store/product_detail.html')

class StoreModelsTestCase(TestCase):
    def test_category_creation(self):
        category = Category.objects.create(name='New Category', slug='new-category')
        self.assertEqual(str(category), 'New Category')

    def test_product_creation(self):
        category = Category.objects.create(name='Another Category', slug='another-category')
        product = Product.objects.create(
            category=category,
            name='Another Product',
            slug='another-product',
            description='Some description',
            specifications='Some specs'
        )
        self.assertEqual(str(product), 'Another Product')
