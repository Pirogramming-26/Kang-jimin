from django.urls import path
from . import views

app_name = 'reviews'

urlpatterns = [
    path('', views.pg_review_list, name='pg_review_list'),
    path('reviews/<int:review_id>', views.pg_review_detail, 
         name='pg_review_detail'),
    path('directors/<int:director_id>', views.pg_director, 
         name='pg_director'),
]