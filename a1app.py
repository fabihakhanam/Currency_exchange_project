"""
User interface for module currency

When run as a script, this module prompts the user for two currencies and 
an amount. It prints out the result of converting the first currency to 
the second.

Author: Fabiha Khanam
Date:  1/12/26
"""

import a1

old_currency = input ("Enter old currency: ")
new_currency= input("Enter new currency: ")
current_amt = input("Enter currency amount: ")

amount = float(current_amt)

result = a1.exchange(old_currency, new_currency, amount)

print('You can exchange ' + str(amount) + ' ' + old_currency + ' for ' + str(result) + ' ' + new_currency + '.')
