from django.urls import path
from . import views
# /p
urlpatterns = [
  path('',views.index),
  path('new',views.new)
]
