from django.urls import path, include
from rest_framework.routers import DefaultRouter
from . import views

router = DefaultRouter()
router.register(r'menu-items', views.MenuItemViewSet, basename='menu-item')
router.register(r'tables', views.TableViewSet, basename='table')
router.register(r'reservations', views.ReservationViewSet, basename='reservation')
router.register(r'orders', views.OrderViewSet, basename='order')
router.register(r'inventory', views.InventoryViewSet, basename='inventory')

urlpatterns = [
    path('', include(router.urls)),
    path('api-auth/', include('rest_framework.urls')),
]