# Method Resolution Order (MRO)

**MRO** means **Method Resolution Order**. It is the ordered list of classes Python searches to find an attribute or method.

Python does not search one parent at random. It follows a specific algorithm that:

- searches the child class first
- searches parent classes according to inheritance order
- visits each class only once
- preserves a consistent and predictable order
- includes `object` at the end

For a method call:

```python
d.process()
```

Python searches the MRO of `D` until it finds `process()`.

## MRO Example from `mro.py`

```python
class A:
    def process(self):
        print("Process in A")


class B(A):
    def process(self):
        print("Process in B")


class C(A):
    def process(self):
        print("Process in C")


class D(B, C):
    pass


d = D()
d.process()
```

Output:

```text
Process in B
```

The output comes from `B.process()`, not `A.process()` or `C.process()`.

## Why Python Selects `B.process()`

The MRO for `D` is:

```text
D -> B -> C -> A -> object
```

This means Python searches in this order:

```mermaid
flowchart TD
    D["D"] --> B["B"]
    D --> C["C"]
    B --> A["A"]
    C --> A
    A --> O["object"]
```

The lookup order is not exactly the same as the visual inheritance diagram. Python also follows C3 linearization rules.

For this hierarchy, the actual MRO is:

```python
print(D.mro())
```

```text
[<class '__main__.D'>,
 <class '__main__.B'>,
 <class '__main__.C'>,
 <class '__main__.A'>,
 <class 'object'>]
```

`d.process()` is resolved as follows:

```text
1. Search D.process()
2. D does not define process()
3. Search B.process()
4. B defines process(), so call B.process()
5. Stop searching
```

## Diamond Inheritance

This hierarchy is a diamond:

```mermaid
flowchart TD
    A["A"] 
    B["B (B.process())"] --> A
    C["C (C.process())"] --> A
    D["D(B, C)"] --> B
    D --> C
```

The root class `A` is shared by `B` and `C`.

Without MRO rules, Python might search `A` too early or visit it twice. The MRO creates one consistent linear path:

```text
D -> B -> C -> A -> object
```

## Left-to-Right Parent Priority

When a class inherits from several parents:

```python
class D(B, C):
    pass
```

`B` has priority over `C` because it is listed first.

Changing the order changes the MRO:

```python
class D(C, B):
    pass


d = D()
d.process()
```

Output:

```text
Process in C
```

The parent order is meaningful when both parents define the same method.

## Two Ways to Inspect MRO

Use `D.mro()`:

```python
print(D.mro())
```

Use `D.__mro__`:

```python
print(D.__mro__)
```

They show the MRO as a list or tuple.

```python
print(D.mro())
# [D, B, C, A, object]

print(D.__mro__)
# (<class 'D'>, <class 'B'>, <class 'C'>, <class 'A'>, <class 'object'>)
```

Use `mro()` for a readable list or `__mro__` when direct tuple access is needed.

## Second MRO Example

The file contains a second hierarchy:

```python
class X:
    pass


class Y:
    pass


class Z:
    pass


class A(X, Y):
    pass


class B(Y, Z):
    pass


class M(B, A, Z):
    pass


print(M.mro())
```

The inheritance graph is:

```mermaid
flowchart TD
    X["X"] --> O["object"]
    Y["Y"] --> O
    Z["Z"] --> O
    A["A(X, Y)"] --> X
    A --> Y
    B["B(Y, Z)"] --> Y
    B --> Z
    M["M(B, A, Z)"] --> B
    M --> A
    M --> Z
```

For this hierarchy, Python returns an MRO similar to:

```text
M -> B -> A -> X -> Y -> Z -> object
```

You should verify it by running:

```python
print(M.mro())
```

The exact hierarchy must follow C3 rules. If Python cannot create a consistent linear order, class creation raises:

```text
TypeError: Cannot create a consistent method resolution order (MRO)
```

For example, circular or contradictory parent orders can be invalid:

```python
class A:
    pass


class B(A):
    pass


# This is invalid because B is already a subclass of A.
class C(A, B):
    pass
```

Python rejects this hierarchy because `A` must appear before `A`'s subclass `B` in the only valid MRO.

## How `super()` Uses MRO

`super()` does not necessarily mean “the direct parent.” It means “continue searching after the current class in the MRO.”

Example:

```python
class A:
    def process(self):
        print("Process in A")


class B(A):
    def process(self):
        print("Process in B")
        super().process()


class C(A):
    def process(self):
        print("Process in C")
        super().process()


class D(B, C):
    def process(self):
        print("Process in D")
        super().process()
```

Call:

```python
d = D()
d.process()
```

Output:

```text
Process in D
Process in B
Process in C
Process in A
```

The call path follows:

```text
D -> B -> C -> A -> object
```

Each `super().process()` continues at the next class in the MRO.

## Real Use Case: Notification Channels

MRO can combine notification capabilities:

```python
class Logger:
    def notify(self):
        print("Logged notification")


class EmailChannel:
    def notify(self):
        print("Email notification")


class SMSChannel:
    def notify(self):
        print("SMS notification")


class UserAlert(Logger, EmailChannel, SMSChannel):
    pass


alert = UserAlert()
alert.notify()
```

Output:

```text
Logged notification
```

The MRO is:

```text
UserAlert -> Logger -> EmailChannel -> SMSChannel -> object
```

Because `Logger` appears first, its `notify()` implementation has priority.

If the requirement should prefer email:

```python
class UserAlert(EmailChannel, Logger, SMSChannel):
    pass
```

Then `EmailChannel.notify()` is used first.

## Real Use Case: Payment Processing

```python
class PayPalPayment:
    def pay(self, amount):
        print(f"Paid ${amount:.2f} with PayPal")


class CardPayment:
    def pay(self, amount):
        print(f"Paid ${amount:.2f} with a card")


class CustomerPayment(PayPalPayment, CardPayment):
    pass


payment = CustomerPayment()
payment.pay(250)
```

Output:

```text
Paid $250.00 with PayPal
```

Here, MRO makes PayPal the default payment implementation.

Parent order is important, but real systems should avoid ambiguous or conflicting method names. If the implementation must be clear, prefer one method override in the final class:

```python
class CustomerPayment(PayPalPayment, CardPayment):
    def pay(self, amount):
        print("Using the configured customer payment method")
        super().pay(amount)
```

This makes the call flow explicit while still allowing `super()` to continue through the MRO.

## Real Use Case: Cooperative Logging

```python
class BaseLogger:
    def process(self):
        print("Base processing")


class SecurityLogger(BaseLogger):
    def process(self):
        print("Security validation")
        super().process()


class AuditLogger(BaseLogger):
    def process(self):
        print("Audit logging")
        super().process()


class ApplicationLogger(SecurityLogger, AuditLogger):
    def process(self):
        print("Application request")
        super().process()
```

Call:

```python
ApplicationLogger().process()
```

Output:

```text
Application request
Security validation
Audit logging
Base processing
```

This is a real-world cooperative chain:

```text
Application processing
-> Security validation
-> Audit logging
-> Base processing
```

Each class performs one responsibility and delegates the rest through `super()`.

## C3 Linearization

Python calculates MRO using a C3 linearization algorithm. C3 attempts to preserve:

- local parent order
- direct base-class relationships
- consistent ancestor order
- one occurrence of every base class

You normally do not need to implement C3 manually. Define ordinary valid inheritance hierarchies and inspect `mro()` when behavior is unclear.

## Summary

- MRO is the ordered class search sequence used for methods and attributes.
- Python searches the child class first.
- MRO is commonly represented as `Child -> Parent1 -> Parent2 -> Base -> object`.
- In `class D(B, C)`, `B` has priority over `C`.
- `D.mro()` and `D.__mro__` inspect the lookup order.
- Diamond inheritance uses MRO to visit shared ancestors predictably.
- `super()` continues to the next class in the MRO.
- A class hierarchy can raise `TypeError` if no consistent MRO exists.
- Parent order is important for method-name conflicts.
- Cooperative `super()` calls allow each class to perform one responsibility.