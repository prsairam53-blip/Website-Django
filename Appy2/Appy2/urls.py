from django.contrib import admin
from django.urls import path, include
import Appy2.views as views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('',include('myapp.urls'))
]