# -*- coding: utf-8 -*-
from django.urls import path
from .views import *

# URLconfのURLパターンを逆引きできるようにアプリ名を登録
# app_name='blogapp'

# URLパターンを登録するためのリスト
urlpatterns = [
    path('signup/', SignupView.as_view(), name='signup'),
    path('signup/done', SignupDoneView.as_view(), name='signup_done'),
    ]
