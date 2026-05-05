def calculate_total(price, tax_rate, discount=0): 
    """ 
    price: total price without tax 

    tax_rate: tax percentage (e.g. 25 for 25%) 

    discount: discount percentage (default 0) 

    returns: price including tax with discount applied before tax is calculated, rounded to 2 decimal places
    """ 
    discounted = price - price * (discount / 100) 
    
    total = discounted + discounted * (tax_rate / 100) 

    return round(total, 2)