# Create your models here.
# models.py
# This file defines the data structure for our app.
# Django will automatically create a database table based on this class.

from django.db import models  # Import Django's model base class

class Stock(models.Model):
    # This class represents ONE stock that a user wants to track.
    # Each instance of this class = one row in the database table.
    
    ticker = models.CharField(max_length=20)
    # CharField = a field that stores text (characters)
    # max_length=20 means the ticker symbol can't be longer than 20 characters
    # Example value: "RELIANCE.NS" or "TCS.NS"
    
    name = models.CharField(max_length=100)
    # Stores the full company name
    # Example value: "Reliance Industries" or "Tata Consultancy Services"
    
    def __str__(self):
        # This tells Django what to display when it shows this object
        # Without this, Django would show "Stock object (1)" which is confusing
        # With this, it shows the actual company name like "Reliance Industries"
        return self.name