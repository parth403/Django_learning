from . import views
from django.urls import path

urlpatterns=[
    path("",views.home,name='home'),
    path("myfunc/",views.myfunction,name='myfunction'),
    path('page/<int:num>',views.page,name='page'),
    path('date_time/',views.current_datetime,name='current_date_time')
]