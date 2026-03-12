from django.urls import path, include
from .views import (UserProfileViewSet, CategoryListViewSet, CategoryDetailViewSet, SubCategoryViewSet, ProductListViewSet, ProductDetailViewSet, ImageProductViewSet,ReviewViewSet, CartViewSet, CartItemListViewSet, CartItemDetailViewSet, FavoriteViewSet, RegisterView, CustomLoginView, LogoutView)
from rest_framework import routers



router = routers.DefaultRouter()

router.register(r'user_profile', UserProfileViewSet, basename='user-profile')
router.register(r'sub_category', SubCategoryViewSet, basename='sub-category')
router.register(r'image_product', ImageProductViewSet, basename='image-product')
router.register(r'review', ReviewViewSet, basename='review')
router.register(r'favorite', FavoriteViewSet, basename='favorite')


urlpatterns = [
    path('', include(router.urls)),

    path('register/', RegisterView.as_view(), name='register'),
    path('login/', CustomLoginView.as_view(), name='login'),
    path('logout/', LogoutView.as_view(), name='logout'),

    path('product/', ProductListViewSet.as_view(), name='product-list'),
    path('product/<int:pk>/', ProductDetailViewSet.as_view(), name='product-detail'),

    path('category/', CategoryListViewSet.as_view(), name='category-list'),
    path('category/<int:pk>/', CategoryDetailViewSet.as_view(), name='category-detail'),

    path('cart/', CartViewSet.as_view(), name='cart_detail'),

    path('cart_items/', CartItemListViewSet.as_view(), name='cart_item_list'),
    path('cart_items/<int:pk>/', CartItemDetailViewSet.as_view(), name='cart_item_detail'),
]