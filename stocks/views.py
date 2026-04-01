# views.py
# This file contains all the logic for handling page requests.
# Each function here corresponds to one page in our app.

from django.shortcuts import render, redirect
# render → takes a template file and returns it as an HTML response
# redirect → sends the user to a different URL

from .models import Stock
# Import our Stock model so we can fetch stocks from the database

def stock_picker(request):
    # This view handles the stock selection page
    # where users choose which stocks they want to track
    
    stocks = Stock.objects.all()
    # Stock.objects.all() fetches ALL stocks from the database
    # This is Django's ORM (Object Relational Mapper)
    # Instead of writing SQL: SELECT * FROM stocks
    # Django lets you write Python: Stock.objects.all()
    # The result is a list of Stock objects
    
    if request.method == 'POST':
        # POST means the user submitted the form
        # (as opposed to GET which just means they visited the page)
        
        selected_tickers = request.POST.getlist('tickers[]')
        # getlist() gets multiple selected values from the form
        # This gives us a list like ['RELIANCE.NS', 'TCS.NS', 'WIPRO.NS']
        # We use getlist() instead of get() because user can select MULTIPLE stocks
        
        request.session['tickers'] = selected_tickers
        # Sessions are like a temporary memory for each user
        # We store selected tickers in the session so we can
        # access them on the next page (stock_tracker page)
        # Think of session like a sticky note attached to the user's browser
        
        return redirect('stock_tracker')
        # After form submission, send user to the stock tracker page
        # 'stock_tracker' refers to the URL name we'll define in urls.py
    
    return render(request, 'stocks/stock_picker.html', {
        'stocks': stocks
        # Pass stocks list to the template so we can display
        # checkboxes for each stock in the HTML
    })

def stock_tracker(request):
    # This view handles the live price tracking page
    
    tickers = request.session.get('tickers', [])
    # Get the tickers the user selected from the session
    # The [] at the end is a default value — if nothing in session, use empty list
    
    return render(request, 'stocks/stock_tracker.html', {
        'tickers': tickers
        # Pass selected tickers to the template
        # The template will use JavaScript to connect via WebSocket
        # and display live prices for these tickers
    })