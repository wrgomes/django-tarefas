"""
URL configuration for setup project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from paginas.views import home, criar_tarefa, excluir_tarefa, completar_tarefa  # Importe a nova função

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', home, name='home'), # Adicionamos name='home'
    path('criar/', criar_tarefa, name='criar_tarefa'), # Nova URL
    path('excluir/<int:id>/', excluir_tarefa, name='excluir_tarefa'), # Nova rota
    path('completar/<int:id>/', completar_tarefa, name='completar_tarefa'),
]

