# DOCSTRINGS

def test(a):
    """
    This is a test function that takes one argument.

    Parameters:
    a (any): The input argument.

    Returns:
    None
    """
    print(a)
    
test("Hello, World!")
help(test)
print(test.__doc__)