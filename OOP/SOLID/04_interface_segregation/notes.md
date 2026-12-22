INTERFACE SEGREGATION PRINCIPLE (ISP)
====================================

Definition:
Clients should not depend on methods
they do not use.

Problem:
Large interfaces force classes to
implement unnecessary methods.

Solution:
Split large interfaces into smaller,
focused interfaces based on client needs.

Python Implementation:
- Abstract Base Classes (ABC)
- Abstract methods
- Protocols
- Duck typing

Benefits:
- Lower coupling
- Easier testing
- Maintainability
- Flexible implementation

Common Mistakes:
- Forcing unsupported methods.
- Creating unnecessarily large interfaces.
- Creating too many tiny interfaces.

SRP vs ISP:
SRP focuses on responsibility.
ISP focuses on interface dependencies.

Remember:
Depend only on what you need.
====================================