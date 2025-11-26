from django.urls import path
from . import views

app_name = 'homage'
urlpatterns = [
    path('', views.index, name='index'),
    path('kyoku/', views.kyoku, name='kyoku'),
    path('song/<int:pk>/', views.song_detail, name='song_detail'),
    path('bungaku/<int:pk>/', views.bunngaku, name='bungaku_detail'),

    path('new/', views.homage_create, name='homage_create'),
    path('edit/<int:pk>/', views.update, name='update'),
    path('signup/', views.signup, name='signup'),
]