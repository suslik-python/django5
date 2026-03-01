from django.contrib import admin
from django.urls import path, inclube

urlpatterns = [
    path('admin/', admin.site.urls),
    path('',inclube ('core.urls'))
]
