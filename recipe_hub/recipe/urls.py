from django.urls import path, include
from . import views

urlpatterns = [
    path('', views.index, name='index' ),
    path('recipes/', views.recipe_list, name="recipe_list" ),
    path('recipes/<str:recipe_name>/', views.recipe_detail, name='recipe-detail'),
    path('category/<str:category>/', views.category_filter, name='category-filter'),
    path('start/', views.index, name='redirect-home'),

]