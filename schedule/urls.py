from django.urls import path
from . import views
from .views import home_view

urlpatterns = [
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('home/', home_view, name='home'),

    path('register/', views.register_view, name='register'),

    path('', views.schedule_view, name='schedule'),
    path('monitor/', views.monitor_view, name='monitor'),
    path('calendar/', views.calendar_view, name='calendar'),

    path('qr/', views.qr_page, name='qr'),

    path('upload/', views.upload_excel, name='upload_excel'),
    path('api/schedule/', views.schedule_api, name='schedule_api'),
    path('add/', views.add_schedule, name='add_schedule'),

    path('my/', views.my_schedule, name='my_schedule'),
]