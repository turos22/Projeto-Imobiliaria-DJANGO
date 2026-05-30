from django.urls import path
from . import views

urlpatterns = [
    path('', views.grid, name='grid'),
    path('novo/', views.chamarForm, name='chamarForm'),
    path('editar/<int:id>/', views.chamarForm, name='chamarForm'),
    path('excluir/<int:id>/', views.excluir_pessoa, name='excluir_pessoa'),
]
