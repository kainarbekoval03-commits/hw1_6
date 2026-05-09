from django.urls import path
from .views import (
    CategoryListCreateAPIView, CategoryDetailAPIView,
    ProductListCreateAPIView, ProductDetailAPIView,
    ReviewListCreateAPIView, ReviewDetailAPIView,
    ProductWithReviewsAPIView, CategoryWithCountAPIView,
)

urlpatterns = [
    path('categories/', CategoryListCreateAPIView.as_view(), name='category-list'),
    path('categories/<int:id>/', CategoryDetailAPIView.as_view(), name='category-detail'),
    path('categories/with-count/', CategoryWithCountAPIView.as_view(), name='category-with-count'),
    path('', ProductListCreateAPIView.as_view(), name='product-list'),
    path('<int:id>/', ProductDetailAPIView.as_view(), name='product-detail'),
    path('reviews/', ReviewListCreateAPIView.as_view(), name='review-list'),
    path('reviews/<int:id>/', ReviewDetailAPIView.as_view(), name='review-detail'),
    path('with-reviews/', ProductWithReviewsAPIView.as_view(), name='product-with-reviews'),
]
