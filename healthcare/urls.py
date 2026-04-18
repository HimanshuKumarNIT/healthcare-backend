"""
URL configuration for healthcare project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""

from doctors.views import DoctorViewSet
from mappings.views import MappingViewSet
from rest_framework.routers import DefaultRouter
from patients.views import PatientViewSet
from rest_framework_simplejwt.views import TokenObtainPairView
from django.contrib import admin
from django.urls import path

from users.views import RegisterView

from django.contrib import admin
from django.urls import path, include

from rest_framework.routers import DefaultRouter

from users.views import RegisterView
from rest_framework_simplejwt.views import TokenObtainPairView
from patients.views import PatientViewSet


router = DefaultRouter()



router.register(
    'patients',
    PatientViewSet,
    basename='patients'
)
router.register(
    'doctors',
    DoctorViewSet,
    basename='doctors'
)

router.register(
    'mappings',
    MappingViewSet,
    basename='mappings'
)

urlpatterns = [

    path(
        'admin/',
        admin.site.urls
    ),

    path(
        'api/auth/register/',
        RegisterView.as_view()
    ),

    path(
        'api/auth/login/',
        TokenObtainPairView.as_view()
    ),

    path(
        'api/',
        include(router.urls)
    ),

]