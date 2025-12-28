from django.urls import path
from . import views

app_name = 'board'  # 네임스페이스 설정

urlpatterns = [
    path('', views.index, name='index'),  # '' 요청이 들어오면 views.index 호출
    path('list/', views.list, name='list'),  # 'list/' 요청이 들어오면 views.list 호출
    path('read/<int:id>/', views.read, name='read'),  # 'read/숫자/' 요청이 들어오면 views.read 호출
    path('regist/', views.regist, name='regist'),  # 'regist/' 요청이 들어오면 views.regist 호출
    path('edit/<int:id>/', views.edit, name='edit'),  # 'edit/숫자/' 요청이 들어오면 views.edit 호출
    path('remove/<int:id>/', views.remove, name='remove'),  # 'remove/숫자/' 요청이 들어오면 views.remove 호출
]