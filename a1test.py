"""
Test script for module a1

When run as a script, this module invokes several procedures that 
test the various functions in the module a1.

Author: Fabiha
Date:   1/12/26
"""
import introcs
import a1

def testA():
    """
    Test procedure for Part A: 
    Testing strings for before_space and after_space functions
    """
    # before space cases: 
    def before_space():
        # normal string with one space: Hello world -> Hello
        introcs.assert_equals("Hello", a1.before_space("Hello World"))
        # string with numbers: 1234 ABCD 
        introcs.assert_equals("1234", a1.before_space("1234 ABCD"))
        # string with multiple spaces: A B C D 
        introcs.assert_equals("A", a1.before_space("A B C D"))
        # shortest valid string allowed by precondition: A B 
        introcs.assert_equals("A", a1.before_space("A B"))

    # after_space cases
    def after_space(): 
        introcs.assert_equals("World",a1.after_space("Hello World"))
        introcs.assert_equals("ABCD",a1.after_space("1234 ABCD"))
        introcs.assert_equals("A", a1.before_space("A B C D"))
        introcs.assert_equals("A", a1.before_space("A B"))

    before_space()
    after_space()
def testB():
    """
    Test procedure for Part B
    Testing key functions such as first_inside_quotes, get_old(json), get_new(json), has_error(json)
    """
    # Tests for first_inside_quotes
    def first_inside_quotes_test():
        # multiple double quotes 
        introcs.assert_equals('A B', a1.first_inside_quotes('A "A B" B "B C" D'))
        # regular case
        introcs.assert_equals('B C', a1.first_inside_quotes('A "B C"'))
        # all string in double quotes 
        introcs.assert_equals('A B C D', a1.first_inside_quotes('"A B C D"'))
        # empty quotes
        introcs.assert_equals('', a1.first_inside_quotes('"'))

    # Tests for get_old(json) 
    def get_old_test(): 
        # regular case "old":"1 Bitcoin" --> '1 Bitcoin'
        json_string = '{ "old":"1 Bitcoin", "new":"9916.0137 Euros", "status":"Succes" }'
        introcs.assert_equals('1 Bitcoin', a1.get_old(json_string))
        # apprivations test case 
        json_string2 = '{ "old":"100 USD", "new":"90 EUR", "status":"Succes" }'
        introcs.assert_equals('100 USD', a1.get_old(json_string2))
        # error test case 
        json_string3 = '{ "old":"N/A", "new":"N/A", "status":"Currency amount is invalid." }'
        introcs.assert_equals('N/A', a1.get_old(json_string3))
        # unusual formatting 
        json_string4 = '{ "status":"Success", "new":"200 Euros", "old":"150 USD"}'
        introcs.assert_equals("150 USD", a1.get_old(json_string4))
    
    def get_new_test(): 
        # Normal case
        json_string = '{ "old":"1 Bitcoin", "new":"9916.0137 Euros", "status":"Succes" }'
        introcs.assert_equals("9916.0137 Euros", a1.get_new(json_string))

        # Different currency
        json_string2 = '{ "old":"100 USD", "new":"90 EUR", "status":"Succes" }'
        introcs.assert_equals("90 EUR", a1.get_new(json_string2))

        # Empty string
        json_string3 = '{ "old":"0 USD", "new":"", "status":"Succes" }'
        introcs.assert_equals("", a1.get_new(json_string3))

    def has_error_test():
        # Normal case: success
        json_string = '{ "old":"1 Bitcoin", "new":"9916.0137 Euros", "status":"Succes" }'
        introcs.assert_equals(False, a1.has_error(json_string))

        # Fail test case
        json_string2 = '{ "old":"100 USD", "new":"", "status":"Fail" }'
        introcs.assert_equals(True, a1.has_error(json_string2))

        # Unknown status
        json_string3 = '{ "old":"50 USD", "new":"45 EUR", "status":"Unknown" }'
        introcs.assert_equals(True, a1.has_error(json_string3))
 
    first_inside_quotes_test()
    get_old_test()
    get_new_test()
    has_error_test()

def testC():
    """
    Test procedure for Part C
    """
    # Normal case: USD to CUP conversion
    json_string = '{ "old":"2.5 United States Dollars", "new":"64.375 Cuban Pesos", "status":"Success" }'
    introcs.assert_equals(json_string, a1.currency_response('USD', 'CUP', 2.5))
    # Different valid conversion 
    json_string2 = '{ "old":"1 United States Dollar", "new":"0.853497 Euros", "status":"Success" }'
    introcs.assert_equals(json_string2, a1.currency_response('USD', 'EUR', 1.0))
    # Test case 3: Invalid currency code (add your own)
    json_string3 = '{ "old":"N/A", "new":"N/A", "status":"Source currency code is invalid." }'
    introcs.assert_equals(json_string3, a1.currency_response('AAA', 'USD', 1.0))
    
def testD():
    """
    Test procedure for Part D
    """
    def is_currency_test(): 
        # true test case 
        introcs.assert_equals(True, a1.is_currency('USD'))
        # false invalid test case
        introcs.assert_equals(False, a1.is_currency('MON'))
        # lowercase true case 
        introcs.assert_equals(False, a1.is_currency('usd'))
        # empty case 
        introcs.assert_equals(False, a1.is_currency(''))

    def exchange_test():
        # normal test case 
        introcs.assert_floats_equal(3.6725,a1.exchange('USD','AED',1))
        # Different amount 
        introcs.assert_floats_equal(64.375, a1.exchange('USD', 'CUP', 2.5))
        # Different currencies 
        introcs.assert_floats_equal(8.53497, a1.exchange('USD', 'EUR', 10.0))
        # Reverse conversion 
        introcs.assert_floats_equal(1.171652, a1.exchange('EUR', 'USD', 1.0))
        
    is_currency_test()
    exchange_test()

testA()
testB()
testC()
testD()
print('Module a1 passed all tests.')
