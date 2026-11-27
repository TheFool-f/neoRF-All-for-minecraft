from django.urls import path
from . import views

app_name = 'login'   # 命名空间，让模板里可以用 'login:xxx'

urlpatterns = [
    path('login/', views.login_account),
]