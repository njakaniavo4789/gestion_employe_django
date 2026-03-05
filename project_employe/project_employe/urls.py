from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('employe_liste/', include('employe.urls')),  # inclut les URLs de l'app
]