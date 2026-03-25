from django.urls import path
from . import views

from django.urls import include, re_path

urlpatterns =[
    path('',views.index, name='index'),
    path('register',views.register, name= 'register'),
    path('create',views.create,name='create'),
    path('showdata',views.showdata,name='showdata'),
    path('edit/<int:id>',views.edit,name='edit'),
    path('update/<int:id>',views.update,name='update'),
    re_path(r'^delete_user/(?P<pk>[0-9]+)/$', views.delete, name='delete')
   ]
