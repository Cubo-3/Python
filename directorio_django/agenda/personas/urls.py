from django.urls import path
from . import views

urlpatterns=[
    path('',views.listar_personas, name='listar_personas'),
    path('mostrar_registro_persona/',views.mostrar_registro_persona,name='mostrar_registro_persona'),
    path('registrar_persona/',views.registrar_persona,name='registrar_persona'),
    path('pre_editar_persona/<int:id>',views.pre_editar_persona,name='pre_editar_persona'),
    path('editar_persona/',views.editar_persona,name='editar_persona'),
    path('eliminar_persona/<int:id>',views.eliminar_persona,name='eliminar_persona'),
    
]