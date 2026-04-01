# stock_project/urls.py
# This is the MAIN URL file — the master map for the entire project
# It connects the project level URLs to each app's URLs

from django.contrib import admin
from django.urls import path, include
# include() lets us connect another urls.py file from an app

urlpatterns = [
    path('admin/', admin.site.urls),
    # Keeps the admin panel working at http://127.0.0.1:8000/admin/
    
    path('', include('stocks.urls')),
    # '' means root URL → http://127.0.0.1:8000/
    # include('stocks.urls') means "for this URL, go look at stocks/urls.py"
    # This connects our stocks app's URLs to the main project
    # Think of it like forwarding calls — main switchboard forwards to department
]