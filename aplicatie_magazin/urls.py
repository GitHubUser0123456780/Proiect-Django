from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name="index"),
    path('info', views.info, name = "info"),
    path('template',views.exemplu_template, name = "exemplu_template"),
    path('template2',views.exemplu_template2,name = "exemplu_template2"),
    path('log',views.log, name="log"),
    path('despre',views.despre, name = "despre"),
    path('istoric', views.istoric, name = "istoric"),
    path('produse',views.produse,name = "produse"),
    path('contact',views.contact, name = "contact"),
    path('cos_virtual',views.cos_virtual, name ="cos_virtual"),
    path('pagina_trimitere_mail',views.pagina_trimitere_mail, name = "pagina_trimitere_mail"),
]