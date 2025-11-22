from django.contrib import admin
from django.urls import path
from principal.views import pruebas, template_view

urlpatterns=[
    path('admin/', admin.site.urls),
    path('pruebas/', pruebas),
    path('template/', template_view),
]
