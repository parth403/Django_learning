from . import views
from django.urls import path

urlpatterns=[
    path('num_of_pages/<int:num>',views.PageNum,name='PageNum'),
    path('upload/',views.upload_file,name='uploadFile'),
    path('redirect2/',views.redirect_view),
    path('image_upload/',views.upload_image,name='image_upload'),
]