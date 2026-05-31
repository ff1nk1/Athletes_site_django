from django.views import View
from rest_framework import routers
from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView, TokenVerifyView,
)
from . import views
from django.urls import path, include
from django.views.decorators.cache import cache_page
router = routers.SimpleRouter()
router.register(r'athletes', views.AthletesViewSet,basename='athletes')

urlpatterns = [
    path('',include(router.urls)),
    path('athletes-list/<int:pk>/',views.AthletesAPIUpdate.as_view(),name='athletes-list-update'),
    path('auth/',include('rest_framework.urls')),
    path('token/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
    path('token/verify/', TokenVerifyView.as_view(), name='token_verify'),
]
