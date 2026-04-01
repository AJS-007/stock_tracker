#register your models here
# admin.py in short
# This file controls what appears in Django's built-in admin panel.
# We need to register our models here so we can manage them visually.

from django.contrib import admin  # Import Django's admin module 
from .models import Stock  # Import our Stock model from models.py 
# The dot in ".models" means "from the same folder as this file"

admin.site.register(Stock)
# This line registers our Stock model with the admin panel
# Now we can add/edit/delete stocks from the admin interface
# Without this line, Stock would be invisible in the admin panel
