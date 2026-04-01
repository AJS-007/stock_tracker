# stocks/urls.py
# This file maps URLs to views specifically for our stocks app
# Think of this as the LOCAL map for the stocks section of our site

from django.urls import path
# path() is used to define a URL pattern

from . import views
# Import all views from views.py in the same folder

urlpatterns = [
    # urlpatterns is a list that Django reads to match URLs to views
    
    path('', views.stock_picker, name='stock_picker'),
    # '' means the root URL → http://127.0.0.1:8000/
    # When someone visits this URL, call stock_picker view
    # name='stock_picker' lets us refer to this URL by name in templates
    
    path('tracker/', views.stock_tracker, name='stock_tracker'),
    # 'tracker/' means → http://127.0.0.1:8000/tracker/
    # When someone visits this URL, call stock_tracker view
    # name='stock_tracker' lets us redirect to this URL by name
]