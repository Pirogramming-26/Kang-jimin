from django.urls import path
from . import views

urlpatterns = [
    path('ideas/', views.idea_list, name='idea-list'),
    path('ideas/<int:pk>/', views.idea_detail, name='idea-detail'),
    path('ideas/create/', views.idea_register, name='idea-register'),
    path('ideas/<int:pk>/update/', views.idea_update, name='idea-update'),
    path('ideas/<int:pk>/delete/', views.idea_delete, name='idea-delete'),
    path('ideas/<int:pk>/star/', views.idea_star, name='idea-star'),
    path('ideas/<int:pk>/interest/', views.idea_interest, name='idea-interest'),

    path('devtools/', views.devtool_list, name='devtool-list'),
    path('devtools/<int:pk>/', views.devtool_detail, name='devtool-detail'),
    path('devtools/create/', views.devtool_register, name='devtool-register'),
    path('devtools/<int:pk>/update/', views.devtool_update, name='devtool-update'),
    path('devtools/<int:pk>/delete/', views.devtool_delete, name='devtool-delete'),
]
