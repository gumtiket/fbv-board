from django.urls import path
from . import views

app_name = 'board'  # 네임스페이스 설정

urlpatterns = [
    path('', views.index, name='index'),  # '' 요청이 들어오면 views.index 호출
]