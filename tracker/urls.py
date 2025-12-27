from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import ProductViewSet, PriceViewSet, PriceAlertViewSet, home

router = DefaultRouter()
router.register('products', ProductViewSet)
router.register('prices', PriceViewSet)
router.register('alerts', PriceAlertViewSet)

urlpatterns = [
    path('', home, name='home'),
    path('api/', include(router.urls)),
]