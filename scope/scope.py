"""
SCOPE IN PYTHON
===============
Scope determines which parts of your code can access a variable.
Python uses the LEGB rule: Local → Enclosing → Global → Built-in
"""

# ============================================================================
# 1. GLOBAL SCOPE
# ============================================================================
print("=" * 70)
print("1. GLOBAL SCOPE - Variables defined at module level")
print("=" * 70)

total = 100  # Global variable - accessible anywhere in the module


def access_global():
    """This function can access global variables"""
    print(f"Accessing global total: {total}")


access_global()
print(f"Global total: {total}\n")


# ============================================================================
# 2. LOCAL SCOPE
# ============================================================================
print("=" * 70)
print("2. LOCAL SCOPE - Variables defined inside functions")
print("=" * 70)


def local_scope_example():
    name = "Alice"  # Local variable - only accessible here
    age = 25  # Local variable
    print(f"Inside function: name = {name}, age = {age}")


local_scope_example()
# print(name)  # ERROR: name is not defined (it's local to the function)
print()


# ============================================================================
# 3. LOCAL vs GLOBAL - Same variable name in different scopes
# ============================================================================
print("=" * 70)
print("3. LOCAL vs GLOBAL - Variable shadowing")
print("=" * 70)

x = "global value"


def shadowing():
    x = "local value"  # This creates a new local variable, doesn't change global
    print(f"Inside function: x = {x}")


print(f"Before function: x = {x}")
shadowing()
print(f"After function: x = {x}")  # Global x is unchanged
print()


# ============================================================================
# 4. USING global KEYWORD
# ============================================================================
print("=" * 70)
print("4. USING global KEYWORD - Modify global variables")
print("=" * 70)

counter = 0


def increment():
    global counter  # Tell Python we want to modify the global variable
    counter += 1


print(f"Initial counter: {counter}")
increment()
print(f"After increment(): {counter}")
increment()
print(f"After another increment(): {counter}")
print()


# ============================================================================
# 5. ENCLOSING SCOPE (Nested Functions)
# ============================================================================
print("=" * 70)
print("5. ENCLOSING SCOPE - Variables from outer function")
print("=" * 70)


def outer():
    message = "Hello"  # Enclosing scope variable

    def inner():
        print(f"Inner function accessing: {message}")

    inner()


outer()
print()


# ============================================================================
# 6. USING nonlocal KEYWORD
# ============================================================================
print("=" * 70)
print("6. USING nonlocal KEYWORD - Modify enclosing variables")
print("=" * 70)


def outer_counter():
    count = 0

    def inner_increment():
        nonlocal count  # Access variable from enclosing scope
        count += 1
        return count

    return inner_increment


counter_func = outer_counter()
print(f"First call: {counter_func()}")
print(f"Second call: {counter_func()}")
print(f"Third call: {counter_func()}")
print()


# ============================================================================
# 7. LEGB RULE - Variable Resolution Order
# ============================================================================
print("=" * 70)
print("7. LEGB RULE - L→E→G→B variable lookup order")
print("=" * 70)

x = "GLOBAL"


def outer_legb():
    x = "ENCLOSING"

    def inner_legb():
        x = "LOCAL"
        print(f"Inside inner: x = {x}")  # Finds LOCAL x
        print(f"Using globals(): x = {globals()['x']}")  # Access GLOBAL x

    inner_legb()
    print(f"Inside outer: x = {x}")  # Finds ENCLOSING x


outer_legb()
print(f"At module level: x = {x}")  # Finds GLOBAL x
print()


# ============================================================================
# 8. BLOCK SCOPE - Python does NOT have block scope!
# ============================================================================
print("=" * 70)
print("8. BLOCK SCOPE - Python has NO block scope (unlike other languages)")
print("=" * 70)

if True:
    block_var = "Inside if block"

print(f"Outside if block: {block_var}")  # This works! block_var is accessible

for i in range(3):
    loop_var = i

print(f"Outside for loop: loop_var = {loop_var}")  # This also works!
print()


# ============================================================================
# 9. BUILT-IN SCOPE
# ============================================================================
print("=" * 70)
print("9. BUILT-IN SCOPE - Python's built-in functions and constants")
print("=" * 70)

print(f"len() is built-in: {len([1, 2, 3])}")
print(f"max() is built-in: {max(5, 10, 3)}")
print(f"type() is built-in: {type('hello')}")
print()


# ============================================================================
# 10. COMMON MISTAKE - Forgetting global keyword
# ============================================================================
print("=" * 70)
print("10. COMMON MISTAKE - Forgetting global keyword")
print("=" * 70)

score = 100


def wrong_modify():
    # score += 10  # ERROR: This would cause UnboundLocalError!
    # Python sees 'score +=' and assumes score is local
    # But it's not assigned before use
    pass


def correct_modify():
    global score
    score += 10
    return score


print(f"Initial score: {score}")
result = correct_modify()
print(f"After modification: {score}")
print()


# ============================================================================
# 11. COMPARING global vs nonlocal
# ============================================================================
print("=" * 70)
print("11. global vs nonlocal - Which to use?")
print("=" * 70)

global_x = "GLOBAL"


def outer_comparison():
    enclosing_x = "ENCLOSING"

    def inner_global():
        global global_x  # Modifies module-level global_x
        global_x = "MODIFIED GLOBAL"

    def inner_nonlocal():
        nonlocal enclosing_x  # Modifies enclosing_x in outer()
        enclosing_x = "MODIFIED ENCLOSING"

    print(f"Before modifications: global_x = {global_x}, enclosing_x = {enclosing_x}")
    inner_global()
    inner_nonlocal()
    print(f"After modifications: global_x = {global_x}, enclosing_x = {enclosing_x}")


outer_comparison()
print(f"At module level: global_x = {global_x}")
print()


# ============================================================================
# 12. ACCESSING SCOPE WITH BUILT-IN FUNCTIONS
# ============================================================================
print("=" * 70)
print("12. ACCESSING SCOPE - globals() and locals()")
print("=" * 70)

test_global = 42


def scope_inspection():
    test_local = 100

    print("Local variables:", locals())
    print("Global variables contain 'test_global':", 'test_global' in globals())


scope_inspection()
print()


# ============================================================================
# 13. BEST PRACTICE - Avoid modifying globals
# ============================================================================
print("=" * 70)
print("13. BEST PRACTICE - Return values instead of modifying globals")
print("=" * 70)

# AVOID THIS:
total_avoid = 0


def add_avoid(amount):
    global total_avoid
    total_avoid += amount


# DO THIS INSTEAD:
def add_better(prices):
    """Return the sum instead of modifying globals"""
    return sum(prices)


prices = [10, 20, 30]
result = add_better(prices)
print(f"Better approach result: {result}")
print()


# ============================================================================
# 14. PRACTICAL EXAMPLE - Closures
# ============================================================================
print("=" * 70)
print("14. PRACTICAL EXAMPLE - Closures using enclosing scope")
print("=" * 70)


def make_multiplier(factor):
    """Returns a function that multiplies by factor"""

    def multiplier(x):
        return x * factor

    return multiplier


times_three = make_multiplier(3)
times_five = make_multiplier(5)

print(f"5 × 3 = {times_three(5)}")
print(f"5 × 5 = {times_five(5)}")
print()

print("=" * 70)
print("SUMMARY: LEGB Rule")
print("=" * 70)
print("""
When Python looks for a variable, it searches in this order:
  1. Local (L)      - Inside current function
  2. Enclosing (E)  - In outer function (for nested functions)
  3. Global (G)     - At module level
  4. Built-in (B)   - Python built-ins (len, print, etc.)

Use 'global' keyword to modify global variables.
Use 'nonlocal' keyword to modify enclosing variables.
Avoid globals when possible - pass parameters and return values instead.
""")
