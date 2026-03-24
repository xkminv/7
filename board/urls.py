from django.urls import path
from .views import *

urlpatterns = [
    path('', AdList.as_view(), name='ad_list'),
    path('ad/<int:pk>/', AdDetail.as_view(), name='ad_detail'),
    path('ad/new/', AdCreate.as_view(), name='ad_create'),
    path('ad/<int:pk>/response/', add_response, name='add_response'),
    path('dashboard/', ResponseDashboard.as_view(), name='dashboard'),
    path('response/<int:pk>/accept/', accept_response, name='accept_response'),
    path('response/<int:pk>/delete/', delete_response, name='delete_response'),
]
