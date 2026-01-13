"""
Module for currency exchange

This module provides several string parsing functions to implement a 
simple currency exchange routine using an online currency service. 
The primary function in this module is exchange.

Author: Fabiha Khanam
Date:   1/12/26
""" 


def before_space(s): 
    """
    Returns a copy of s up to, but not including, the first space

    Parameter s: the string to slice
    Precondition: s is a string with at least one space
    "4.502 Euros"
    """
    before_s = s.find(" ") 
    return s[:before_s]

def after_space(s): 
    """
    Returns a copy of s after the first space

    Parameter s: the string to slice
    Precondition: s is a string with at least one space
    """
    after_s = s.find(" ")
    return s[after_s+1:]    
 
def first_inside_quotes(s): 
    """ 
    Returns the first substring of s between two (double) quotes

    A quote character is one that is inside a string, not one that 
    delimits it.  We typically use single quotes (') to delimit a 
    string if want to use a double quote character (") inside of it.

    Examples:
    first_inside_quotes('A "B C" D') returns 'B C'
    first_inside_quotes('A "B C" D "E F" G') returns 'B C', 
    because it only picks the first such substring

    Parameter s: a string to search
    Precondition: s is a string containing at least two double quotes
    """
    q_1 = s.find('"')
    q_2 = s.find('"',q_1+1)
    substring = s[q_1+1:q_2]
    return substring 

def get_old(json): 
    """
    Returns the old value in the response to a currency query

    Given a JSON response to a currency query, this returns the string inside 
    double quotes (") immediately following the keyword "old". For example, if 
    the JSON is

    '{ "old":"1 Bitcoin", "new":"9916.0137 Euros", "status":"Succes" }'

    then this function returns '1 Bitcoin' (not '"1 Bitcoin"').

    This function returns 'N/A' if the JSON response contains an error message.

    Parameter json: a json string to parse
    Precondition: json is the response to a currency query
    """
    old = json.find('"old"')
    colon = json.find(':', old)
    return first_inside_quotes(json[colon:])

def get_new(json):
    """ 
    Returns the new value in the response to a currency query

    Given a JSON response to a currency query, this returns the string inside 
    double quotes (") immediately following the keyword "new". For example, if 
    the JSON is

    '{ "old":"1 Bitcoin", "new":"9916.0137 Euros", "status":"Succes" }'

    then this function returns '9916.0137 Euros' (not '"9916.0137 Euros"').

    This function returns 'N/A' if the JSON response contains an error message.

    Parameter json: a json string to parse
    Precondition: json is the response to a currency query
    """
    new = json.find('"new"')
    colon = json.find(':', new)
    return first_inside_quotes(json[colon:])
    
def has_error(json):
    """
    Returns True if the query has an error; False otherwise.

    Given a JSON response to a currency query, this returns true if the status
    is anything other than 'Success'. For example, if the JSON is

    '{ "old":"N/A", "new":"N/A", "status":"Currency amount is invalid." }'

    then the query is not valid, so this function returns True (It 
    does NOT return the message 'Currency amount is invalid').

    Parameter json: a json string to parse
    Precondition: json is the response to a currency query
    """

    status = json.find('"status"')
    colon= json.find(':', status)
    status_value = first_inside_quotes(json[colon:])
    return status_value != "Success"

def currency_response(src, dst, amt):
    """
    Returns a JSON string that is a response to a currency query.

    A currency query converts amt money in currency old to the 
    currency new. The response should be a string of the form    

        '{ "old":"<old-amt>", "new":"<new-amt≫", "status":"Success" }' 

    where the values old-amount and new-amount contain the value 
    and name for the original and new currencies. If the query is 
    invalid, both old-amount and new-amount will be 'N/A', while 
    "status" will have an error message.

    Parameter src: the currency on hand (the old value)
    Precondition: src is a string with no spaces or non-letters

    Parameter dst: the currency to convert to (the new value)
    Precondition: dst is a string with no spaces or non-letters
        
    Parameter amt: amount of currency to convert
    Precondition: amt is a float
    """
    import introcs  
    url = "http://cs1110.cs.cornell.edu/2025fa/a1?old=" + src + "&new=" + dst + "&amt=" + str(amt)
    return introcs.urlread(url)

    
def is_currency(code):
    """
    Returns: True if code is a valid (3 letter code for a) currency
    It returns False otherwise.

    Parameter code: the currency code to verify
    Precondition: code is a string with no spaces or non-letters.
    """ 
    # use helper func
    return not has_error(currency_response(code, code, 3.4))



def exchange(src, dst, amt):
    """
    Returns the amount of currency received in the given exchange.

    In this exchange, the user is changing amt money in currency src to the 
    currency dst. The value returned represents the amount in currency dst.

    The value returned has type float.

    Parameter src: the currency on hand (the old value)
    Precondition: src is a string for a valid currency code

    Parameter dst: the currency to convert to (the new value)
    Precondition: dst is a string for a valid currency code

    Parameter amt: amount of currency to convert
    Precondition: amt is a float
    """
    new_value = get_new(currency_response(src, dst, amt))
    number_str = before_space(new_value)
    
    # Convert to float and return
    return float(number_str)
