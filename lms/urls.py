from . import views
from django.urls import path
from .views import MyView,BookView,BookGetView,LoginView

urlpatterns=[
    path('register/',views.registration,name='registration'),
    path('reg_succ/',views.reg_success,name='reg_succ'),

    path('login/',LoginView.as_view(),name='book_login'),
    path('logout/',views.LogoutView.as_view(),name='logout'),

    path('demo_form/',views.demo,name='demo_form'),

    path('all_book_list/',views.book_list,name='all_book_list'),
    path('book/',MyView.as_view(),name='book_list'),
    path('book_view/',views.BookView.as_view()),
    path('book_detail/<int:pk>/',views.BookGetView.as_view(),name='book_detail'),
    path('book_create/',views.BookCreateView.as_view(),name='book_create'),
    path('book_update/<int:pk>/',views.BookUpdateView.as_view(),name='book_update'),
    path('book_delete/<int:pk>/',views.BookDeleteView.as_view(),name='book_delete'),
    path('register_form/',views.RegisterView.as_view()),
    path('test/',views.test,name='test'),
    path('ws-test/', views.websocket_test, name='websocket_test'),
   
]