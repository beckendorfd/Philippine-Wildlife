from django.urls import path
from . import views

urlpatterns = [
    path('wildlife_list/', views.wildlife_list, name='wildlife_list'),
    path('wildlife_list/details/<int:id>/', views.details, name='details'),

]