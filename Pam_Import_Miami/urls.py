"""
URL configuration for Pam_Import_Miami project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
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
from compra.views import Marcalist,MarcaDetail,TiendaList,TiendaDetail,PeriodoList,PeriodoDetail,CompraList,CompraDetail,DetalleList,DetalleDetail
from modelo_IA.views import ChatbotView,ConversationHistoryView,ConversationDetailView



urlpatterns = [
    path('admin/', admin.site.urls),
    path('marcas/',Marcalist.as_view(),name="marca_list"),
    path('marcas/<int:pk>/',MarcaDetail.as_view(),name='marca_detail'),
    path('tienda/',TiendaList.as_view(),name="marca_list"),
    path('tienda/<int:pk>/',TiendaDetail.as_view(),name='marca_detail'),
    path('periodo/',PeriodoList.as_view(),name="marca_list"),
    path('periodo/<int:pk>/',PeriodoDetail.as_view(),name='marca_detail'),
    path('compra/',CompraList.as_view(),name="marca_list"),
    path('compra/<int:pk>/',CompraList.as_view(),name='marca_detail'),
    path('detalle/',DetalleList.as_view(),name="marca_list"),
    path('detalle/<int:pk>/',DetalleDetail.as_view(),name='marca_detail'),
    path('api/generate/',ChatbotView.as_view(), name='chatbot'),
    path('conversations/',ConversationHistoryView.as_view(), name='conversation-history'),
    path('conversations/<int:pk>/',ConversationDetailView.as_view(), name='conversation-detail')
]
