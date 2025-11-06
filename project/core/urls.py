# -*- coding: utf-8 -*-
from django.urls import path
from .views import *

# URLconfのURLパターンを逆引きできるようにアプリ名を登録
# app_name='blogapp'

# URLパターンを登録するためのリスト
urlpatterns = [
    path('', HomeView.as_view(), name='home'),
    path('item/<int:pk>/', ItemView.as_view(), name='item'),
    path('cart/', CartView.as_view(), name='cart'),
    path('order/', OrderView.as_view(), name='order'),
    path('success/', SuccessView.as_view(), name='success'),
    ]
