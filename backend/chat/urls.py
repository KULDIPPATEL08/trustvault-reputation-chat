from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('login/', views.login_page, name='login_page'),
    path('signup/', views.signup_page, name='signup_page'),
    path('room/<uuid:room_id>/', views.room, name='room'),
    path('room/<uuid:room_id>/share/', views.share_room, name='share_room'),
    path('create/', views.create_room, name='create_room'),
    path('api/room/<uuid:room_id>/messages/', views.get_messages, name='get_messages'),
    path('api/room/<uuid:room_id>/send/', views.send_message, name='send_message'),
    path('api/room/<uuid:room_id>/generate-invite/', views.generate_invite_code, name='generate_invite_code'),
    path('join/', views.join_with_code, name='join_with_code'),
] 