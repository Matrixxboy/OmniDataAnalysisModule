# 🐍 Comprehensive Python OOP Guide: Polymorphism & Encapsulation

Object-Oriented Programming (**OOP**) is a programming paradigm based on the concept of **objects**, which bundle data (attributes/state) and code (methods/behavior).

---

## 📑 Table of Contents

1. [Foundations of Object-Oriented Programming](#1-foundations-of-object-oriented-programming)
   - [The 4 Core Pillars](#the-4-core-pillars-of-oop)
   - [Python's Object Model & Philosophy](#pythons-object-model--philosophy)
2. [Deep Dive: Encapsulation](#2-deep-dive-encapsulation)
   - [Core Concept & Intuition](#what-is-encapsulation)
   - [Access Modifiers & Naming Conventions](#access-modifiers-in-python)
   - [Under the Hood: Name Mangling & `__dict__`](#under-the-hood-name-mangling)
   - [The Pythonic Way: `@property`, `@setter`, and `@deleter`](#the-pythonic-way-property-getter--setter)
   - [Advanced Encapsulation: `__slots__` and Immutability](#advanced-encapsulation-techniques)
   - [Comprehensive Real-World Project: Banking System](#real-world-project-secure-bank-account-system)
3. [Deep Dive: Polymorphism](#3-deep-dive-polymorphism)
   - [Core Concept & Intuition](#what-is-polymorphism)
   - [Duck Typing ("If it walks like a duck...")](#1-duck-typing-dynamic-polymorphism)
   - [Method Overriding & Inheritance (Subtype Polymorphism)](#2-method-overriding-subtype-polymorphism)
   - [Understanding `super()` and Method Resolution Order (MRO)](#understanding-super-and-mro)
   - [Operator Overloading & Dunder (Magic) Methods](#3-operator-overloading--dunder-methods)
   - [Method Overloading in Python (Single Dispatch & Typing Overloads)](#4-method-overloading-strategies-in-python)
   - [Interface Enforcement via Abstract Base Classes (`abc`)](#5-abstract-base-classes-abcs-and-interface-polymorphism)
   - [Comprehensive Real-World Project: Universal Notification Engine](#real-world-project-universal-notification-engine)
4. [Synergy: Polymorphism + Encapsulation in Action](#4-synergy-polymorphism--encapsulation-in-action)
   - [Real-World Architecture: E-Commerce Payment Pipeline](#architectural-case-study-e-commerce-payment-pipeline)
5. [Comparison & Diagnostic Matrix](#5-comparison--diagnostic-matrix)
6. [Best Practices vs. Common Anti-Patterns](#6-best-practices-vs-common-anti-patterns)
7. [Quick Memory Cheatsheet](#7-quick-memory-cheatsheet)

---

# 1. Foundations of Object-Oriented Programming

## The 4 Core Pillars of OOP

```
                   ┌─────────────────────────────────────────┐
                   │    Object-Oriented Programming (OOP)    │
                   └────────────────────┬────────────────────┘
          ┌─────────────────┬───────────┴───────────┬─────────────────┐
          ▼                 ▼                       ▼                 ▼
   ┌─────────────┐   ┌─────────────┐         ┌─────────────┐   ┌─────────────┐
   │Encapsulation│   │ Abstraction │         │ Inheritance │   │Polymorphism │
   │ Data hiding │   │ Hiding      │         │ Code reuse  │   │ Multiple    │
   │  & access   │   │ complexity  │         │ & hierarchy │   │ forms/one   │
   │   control   │   │ & internals │         │  extension  │   │  interface  │
   └─────────────┘   └─────────────┘         └─────────────┘   └─────────────┘
```

1. **Encapsulation**: Bundling state and operations together while restricting direct access to internal representations.
2. **Abstraction**: Hiding internal implementation complexities behind a clean, high-level interface.
3. **Inheritance**: Creating hierarchical relationships where a child class derives attributes and behaviors from parent classes.
4. **Polymorphism**: Allowing entities (methods, operators, functions) to perform different operations across different types through a unified interface.

---

## Python's Object Model & Philosophy

* **"Everything is an Object"**: In Python, functions, modules, strings, integers, and classes are first-class objects.
* **"We Are All Consenting Adults Here"**: Python does not strictly enforce access boundaries at the compiler/runtime level with hard keywords like `private` or `protected` (as in C++ or Java). Instead, it relies on conventions, descriptors, and name mangling to guide maintainable software design.
* **Duck Typing & Dynamic Dispatch**: Python determines method applicability at runtime based on the presence of attributes and methods, rather than strict nominal type hierarchies.

---

# 2. Deep Dive: Encapsulation

## What is Encapsulation?

**Encapsulation** is the practice of:
1. **Co-locating Data and Behavior**: Wrapping state (attributes) and behavior (methods) together inside a single logical unit (`class`).
2. **Information Hiding & Access Control**: Guarding an object's internal state against arbitrary modification, ensuring invariants and business rules cannot be corrupted by external code.

### Why Encapsulation Matters

Without encapsulation, external code can directly manipulate internal attributes into invalid states:

```python
# ❌ DANGEROUS: Without Encapsulation
class Account:
    def __init__(self, balance):
        self.balance = balance

acc = Account(1000)
acc.balance = -5000000  # 💥 Corrupted state: Negative balance allowed without checks!
```

---

## Access Modifiers in Python

Python specifies access levels using **naming conventions**:

| Access Level | Naming Convention | Accessibility | Intended Usage |
| :--- | :--- | :--- | :--- |
| **Public** | `attribute` | Everywhere (inside & outside) | Public API contract intended for callers |
| **Protected** | `_attribute` (Single underscore) | Class & Subclasses (by convention) | Internal helper; external callers should NOT touch |
| **Private** | `__attribute` (Double underscore) | Within the defining class only | Internal private state via name mangling |

### 1. Public Attributes
Available freely for read/write access.

```python
class Vehicle:
    def __init__(self, brand: str, speed_limit: int):
        self.brand = brand              # Public
        self.speed_limit = speed_limit  # Public

v = Vehicle("Tesla", 250)
print(v.brand)        # Accessible
v.speed_limit = 280   # Directly modifiable
```

### 2. Protected Attributes (`_single_leading_underscore`)
Indicates an attribute or helper method is an **implementation detail**. Python will not prevent access, but linters, IDEs, and developers treat it as non-public.

```python
class Engine:
    def __init__(self):
        self._operating_temperature = 90  # Protected: Internal to engine logic

    def _cool_down(self):                 # Protected helper method
        self._operating_temperature -= 10

e = Engine()
# Technically possible, but violates conventions and breaks abstraction:
print(e._operating_temperature)
```

### 3. Private Attributes (`__double_leading_underscore`)
Triggers Python's **Name Mangling** to prevent accidental overrides in subclasses and discourage direct external tampering.

```python
class BankVault:
    def __init__(self, passcode: str):
        self.__passcode = passcode  # Private attribute

vault = BankVault("secret_123")

# Attempting direct access raises AttributeError:
try:
    print(vault.__passcode)
except AttributeError as e:
    print("Direct access blocked:", e)
```

---

## Under the Hood: Name Mangling

When Python sees an attribute starting with two or more leading underscores (and at most one trailing underscore), it rewrites the attribute name internally in the format:

$$\text{Mangled Name} = \texttt{\_ClassName\_\_attribute}$$

### Inspecting `__dict__`

```python
class SecurityToken:
    def __init__(self, secret: str):
        self.__secret = secret

token = SecurityToken("jwt_secret_token_xyz")

# Inspect the object's attribute dictionary:
print(token.__dict__)
# Output: {'_SecurityToken__secret': 'jwt_secret_token_xyz'}

# Access is possible via the mangled identifier (not recommended for production):
print(token._SecurityToken__secret)  # 'jwt_secret_token_xyz'
```

> [!NOTE]
> Name mangling is primarily designed to prevent **namespace collisions** when subclasses override base class methods or attributes, not as a cryptographic or airtight security barrier.

---

## The Pythonic Way: `@property` Getter & Setter

In languages like Java or C++, developers write manual `get_field()` and `set_field(val)` boilerplate methods. Python provides the **`@property` decorator** to allow attribute access syntax while executing custom validation and logic behind the scenes.

### Complete Getter, Setter, and Deleter Lifecycle

```python
class Employee:
    def __init__(self, name: str, salary: float):
        self.name = name
        self._salary = None  # Will be validated through setter
        self.salary = salary # Triggers @salary.setter

    # 1. Getter
    @property
    def salary(self) -> float:
        """The salary property getter."""
        return self._salary

    # 2. Setter (Validation & Business Logic)
    @salary.setter
    def salary(self, amount: float):
        if not isinstance(amount, (int, float)):
            raise TypeError("Salary must be a numeric value.")
        if amount < 0:
            raise ValueError("Salary cannot be negative.")
        self._salary = float(amount)

    # 3. Deleter (Cleanup Logic)
    @salary.deleter
    def salary(self):
        print(f"Audit log: Resetting salary for {self.name}.")
        self._salary = 0.0

    # 4. Computed / Read-Only Property (No setter defined)
    @property
    def annual_tax(self) -> float:
        """Dynamically calculated derived property."""
        return self._salary * 0.20


# Usage Demo:
emp = Employee("Alice", 75000.0)

# Natural attribute access triggers the getter:
print(f"Base Salary: ${emp.salary:,.2f}")       # Base Salary: $75,000.00
print(f"Annual Tax:  ${emp.annual_tax:,.2f}")   # Annual Tax:  $15,000.00

# Natural assignment triggers validation in the setter:
emp.salary = 82000.0
print(f"Updated Salary: ${emp.salary:,.2f}")

# Invalid assignment triggers clean exception handling:
try:
    emp.salary = -500
except ValueError as err:
    print("Validation Error:", err)  # Validation Error: Salary cannot be negative.

# Deleting the property:
del emp.salary
print(f"Salary after deletion: ${emp.salary}")  # 0.0
```

---

## Advanced Encapsulation Techniques

### 1. Restricting Attribute Creation with `__slots__`
By default, Python objects store their instance attributes in a dynamic dictionary `__dict__`. Using `__slots__` locks the instance to predefined attributes, saving memory and preventing callers from adding arbitrary attributes.

```python
class ImmutableCoordinate:
    __slots__ = ('_x', '_y')  # Only _x and _y are permitted

    def __init__(self, x: float, y: float):
        self._x = x
        self._y = y

    @property
    def x(self) -> float:
        return self._x

    @property
    def y(self) -> float:
        return self._y

coord = ImmutableCoordinate(10.5, 20.0)
print(f"Point: ({coord.x}, {coord.y})")

try:
    coord.z = 30.0  # Raises AttributeError
except AttributeError as e:
    print("Cannot attach new attribute:", e)
```

---

## Real-World Project: Secure Bank Account System

Here is a fully encapsulated bank account model incorporating invariant preservation, transaction histories, access control, and property validation.

```python
from datetime import datetime
from typing import List, Dict

class BankAccount:
    """Production-grade encapsulated BankAccount."""

    def __init__(self, account_holder: str, initial_deposit: float = 0.0):
        if initial_deposit < 0:
            raise ValueError("Initial deposit cannot be negative.")

        self.account_holder = account_holder
        self.__balance: float = float(initial_deposit)
        self.__transaction_history: List[Dict[str, any]] = []
        self._log_transaction("INITIAL_DEPOSIT", initial_deposit)

    # Read-only property: external code cannot reassign account balance directly
    @property
    def balance(self) -> float:
        return self.__balance

    # Controlled mutation via explicit business methods
    def deposit(self, amount: float) -> float:
        if amount <= 0:
            raise ValueError("Deposit amount must be strictly greater than 0.")
        self.__balance += amount
        self._log_transaction("DEPOSIT", amount)
        return self.__balance

    def withdraw(self, amount: float) -> float:
        if amount <= 0:
            raise ValueError("Withdrawal amount must be strictly positive.")
        if amount > self.__balance:
            raise ValueError(f"Insufficient funds. Requested ${amount}, Available: ${self.__balance}")

        self.__balance -= amount
        self._log_transaction("WITHDRAWAL", amount)
        return self.__balance

    # Protected helper method
    def _log_transaction(self, tx_type: str, amount: float):
        self.__transaction_history.append({
            "timestamp": datetime.now().isoformat(),
            "type": tx_type,
            "amount": amount,
            "balance_after": self.__balance
        })

    def get_statement(self) -> List[Dict[str, any]]:
        # Returns a defensive copy to prevent external mutation of the history
        return [record.copy() for record in self.__transaction_history]


# Testing the System:
account = BankAccount("Sarah Connor", 5000.0)
account.deposit(1200.0)
account.withdraw(450.0)

print(f"Current Balance: ${account.balance:,.2f}")

# Attempting direct tampering fails:
try:
    account.balance = 10000000.0  # AttributeError: can't set attribute
except AttributeError as e:
    print("Direct mutation blocked:", e)
```

---

# 3. Deep Dive: Polymorphism

## What is Polymorphism?

**Polymorphism** (from Greek *poly* = many, *morph* = form) is the ability of different types or classes to respond to the **same interface or method call** in their own unique ways.

```
                   ┌─────────────────────────────────────────┐
                   │           Client Code Request           │
                   │               `item.draw()`             │
                   └────────────────────┬────────────────────┘
                                        │
           ┌────────────────────────────┼────────────────────────────┐
           ▼                            ▼                            ▼
  ┌─────────────────┐          ┌─────────────────┐          ┌─────────────────┐
  │     Circle      │          │    Rectangle    │          │    Triangle     │
  │ Renders arcs &  │          │ Renders 4 lines │          │ Computes 3      │
  │ radius geometry │          │ & boundary box  │          │ vertices & fill │
  └─────────────────┘          └─────────────────┘          └─────────────────┘
```

In Python, polymorphism manifests in 5 major forms:
1. **Duck Typing** (Dynamic / Protocol-based Polymorphism)
2. **Method Overriding** (Subtype Polymorphism via Inheritance)
3. **Operator Overloading** (Ad-hoc Polymorphism via Dunder Methods)
4. **Method Overloading Strategies** (`singledispatch` & type hints)
5. **Abstract Base Classes** (Interface enforcement via `abc`)

---

## 1. Duck Typing (Dynamic Polymorphism)

> *"If it walks like a duck and quacks like a duck, treat it like a duck."*

Python cares about what an object **can do** (its methods and attributes), not what class it was instantiated from. Callers do not need `isinstance` checks.

```python
class PDFExporter:
    def export(self, data: str) -> str:
        return f"[PDF Document Generated with: {data}]"

class ExcelExporter:
    def export(self, data: str) -> str:
        return f"[Excel Spreadsheet Generated with: {data}]"

class JSONExporter:
    def export(self, data: str) -> str:
        return f'{{"data": "{data}"}}'


# The consumer function does not care about the concrete type.
# As long as the object provides `.export()`, it works!
def generate_report(exporter, content: str):
    print(exporter.export(content))


# Execution:
generate_report(PDFExporter(), "Quarterly Financials")
generate_report(ExcelExporter(), "Sales Data 2026")
generate_report(JSONExporter(), "System Log Events")
```

---

## 2. Method Overriding (Subtype Polymorphism)

When a subclass provides its own specific implementation of a method that is already defined in its superclass, it is **overriding** that method.

```python
class AudioStream:
    def play(self):
        print("Playing generic compressed audio stream...")

class MP3Stream(AudioStream):
    def play(self):
        print("Decoding MP3 frames (MPEG-1 Layer III) and streaming audio...")

class FLACStream(AudioStream):
    def play(self):
        print("Decoding lossless FLAC stream at 24-bit 96kHz...")

class AACStream(AudioStream):
    def play(self):
        print("Decoding Advanced Audio Coding (AAC) high-efficiency stream...")


# Polymorphic execution across a heterogeneous collection
playlist: list[AudioStream] = [MP3Stream(), FLACStream(), AACStream()]

for track in playlist:
    track.play()
```

---

## Understanding `super()` and MRO

When overriding methods, you often want to **extend** rather than completely replace base class behavior. Use `super()` to invoke the parent class method safely according to the **Method Resolution Order (MRO)**.

```python
class BaseLogger:
    def log(self, message: str):
        print(f"[LOG]: {message}")

class TimestampLogger(BaseLogger):
    def log(self, message: str):
        # Extending base behavior by prepending a timestamp
        timestamp = "2026-09-09 08:47:00"
        super().log(f"[{timestamp}] {message}")

class EncryptedLogger(TimestampLogger):
    def log(self, message: str):
        # Additional layer of transformation
        encrypted_msg = f"<ENCRYPTED>{message}</ENCRYPTED>"
        super().log(encrypted_msg)

logger = EncryptedLogger()
logger.log("User login successful.")
# Output: [LOG]: [2026-09-09 08:47:00] <ENCRYPTED>User login successful.</ENCRYPTED>

# Inspecting the C3 Linearization MRO:
print(EncryptedLogger.mro())
# [EncryptedLogger, TimestampLogger, BaseLogger, object]
```

---

## 3. Operator Overloading & Dunder Methods

Python allows developers to define how built-in operators (`+`, `-`, `*`, `==`, `<`, `[]`, etc.) and functions (`len()`, `str()`, `repr()`) behave with custom objects by implementing special **Dunder (Double Under) Methods**.

### Common Polymorphic Dunder Methods

| Operator / Built-in | Dunder Method | Purpose |
| :--- | :--- | :--- |
| `+` | `__add__(self, other)` | Vector addition, arithmetic, or concatenation |
| `-` | `__sub__(self, other)` | Subtraction / difference |
| `*` | `__mul__(self, other)` | Scalar or matrix multiplication |
| `==` | `__eq__(self, other)` | Equality comparison |
| `<` | `__lt__(self, other)` | Less-than sorting comparisons |
| `len(obj)` | `__len__(self)` | Return container length |
| `obj[key]` | `__getitem__(self, key)` | Indexing or dictionary key access |
| `str(obj)` | `__str__(self)` | Readable string representation for end users |
| `repr(obj)` | `__repr__(self)` | Unambiguous official representation for debugging |

### Real-World Example: Mathematical 2D Vector

```python
import math

class Vector2D:
    def __init__(self, x: float, y: float):
        self.x = float(x)
        self.y = float(y)

    # 1. Developer Representation
    def __repr__(self) -> str:
        return f"Vector2D({self.x}, {self.y})"

    # 2. User-facing Representation
    def __str__(self) -> str:
        return f"({self.x}i + {self.y}j)"

    # 3. Vector Addition: v1 + v2
    def __add__(self, other):
        if isinstance(other, Vector2D):
            return Vector2D(self.x + other.x, self.y + other.y)
        return NotImplemented

    # 4. Scalar Multiplication: v * k
    def __mul__(self, scalar: float):
        if isinstance(scalar, (int, float)):
            return Vector2D(self.x * scalar, self.y * scalar)
        return NotImplemented

    # 5. Equality Check: v1 == v2
    def __eq__(self, other) -> bool:
        if isinstance(other, Vector2D):
            return math.isclose(self.x, other.x) and math.isclose(self.y, other.y)
        return False

    # 6. Magnitude calculation: len(v) or abs(v)
    def __abs__(self) -> float:
        return math.hypot(self.x, self.y)


# Polymorphic Operator In Action:
v1 = Vector2D(3, 4)
v2 = Vector2D(1, 2)

v3 = v1 + v2           # Calls __add__ -> Vector2D(4.0, 6.0)
v4 = v1 * 3            # Calls __mul__ -> Vector2D(9.0, 12.0)
magnitude = abs(v1)    # Calls __abs__ -> 5.0

print(f"v1 + v2     = {v3}")
print(f"v1 * 3      = {v4}")
print(f"|v1|        = {magnitude}")
print(f"v1 == (3,4) = {v1 == Vector2D(3, 4)}")
```

---

## 4. Method Overloading Strategies in Python

Unlike C++ or Java, Python does **not** support traditional method overloading by defining multiple methods with the same name and differing parameter signatures in the same class. Defining a second method with the same name will silently overwrite the first.

Python provides three idiomatic alternatives:

### Approach A: Default Arguments and `*args` / `**kwargs`

```python
class GeometryCalculator:
    def area(self, shape: str, *dimensions):
        if shape == "circle":
            radius = dimensions[0]
            return 3.14159 * radius ** 2
        elif shape == "rectangle":
            length, width = dimensions[0], dimensions[1]
            return length * width
        elif shape == "square":
            side = dimensions[0]
            return side * side
        raise ValueError(f"Unknown shape: {shape}")
```

### Approach B: `@singledispatchmethod` (`functools`)

Provides clean functional overloading based on the **first argument's type**:

```python
from functools import singledispatchmethod

class DataFormatter:
    @singledispatchmethod
    def format(self, val):
        raise NotImplementedError(f"Unsupported format type: {type(val)}")

    @format.register(int)
    def _(self, val: int) -> str:
        return f"INTEGER: {val:,}"

    @format.register(float)
    def _(self, val: float) -> str:
        return f"CURRENCY: ${val:,.2f}"

    @format.register(list)
    def _(self, val: list) -> str:
        return f"ARRAY[{len(val)}]: {', '.join(str(x) for x in val)}"


fmt = DataFormatter()
print(fmt.format(1000000))        # INTEGER: 1,000,000
print(fmt.format(1249.5))         # CURRENCY: $1,249.50
print(fmt.format(["A", "B", "C"]))# ARRAY[3]: A, B, C
```

---

## 5. Abstract Base Classes (ABCs) and Interface Polymorphism

When building large-scale software, relying solely on informal duck typing can lead to runtime `AttributeError` surprises if a subclass forgets to implement a required method.

The `abc` module allows you to define **formal interfaces and contracts**.

```python
from abc import ABC, abstractmethod

class DatabaseConnector(ABC):
    """Abstract Base Class serving as a strict interface contract."""

    @abstractmethod
    def connect(self, connection_string: str) -> bool:
        """Establish connection to database."""
        pass

    @abstractmethod
    def execute_query(self, query: str) -> list:
        """Execute a query and return results."""
        pass

    @abstractmethod
    def disconnect(self):
        """Clean up connection handles."""
        pass


class PostgreSQLConnector(DatabaseConnector):
    def connect(self, connection_string: str) -> bool:
        print(f"Connecting to Postgres with: {connection_string}")
        return True

    def execute_query(self, query: str) -> list:
        print(f"Executing Postgres SQL: {query}")
        return [{"id": 1, "status": "active"}]

    def disconnect(self):
        print("Postgres connection closed.")


# If a class fails to implement all abstract methods, Python raises a TypeError at instantiation:
class IncompleteConnector(DatabaseConnector):
    def connect(self, connection_string: str) -> bool:
        return True
    # Missing execute_query and disconnect!

try:
    bad_db = IncompleteConnector()
except TypeError as e:
    print("Cannot instantiate incomplete subclass:", e)
```

---

## Real-World Project: Universal Notification Engine

A production-ready polymorphic notification system where client code remains entirely decoupled from concrete delivery channels.

```python
from abc import ABC, abstractmethod
from typing import List

# 1. Unified Abstract Contract
class NotificationChannel(ABC):
    @abstractmethod
    def send(self, recipient: str, message: str) -> bool:
        pass


# 2. Concrete Polymorphic Implementations
class EmailChannel(NotificationChannel):
    def __init__(self, smtp_server: str):
        self.smtp_server = smtp_server

    def send(self, recipient: str, message: str) -> bool:
        print(f"[Email ({self.smtp_server})] -> Sent to '{recipient}': {message}")
        return True


class SMSChannel(NotificationChannel):
    def __init__(self, twilio_sid: str):
        self.twilio_sid = twilio_sid

    def send(self, recipient: str, message: str) -> bool:
        print(f"[SMS Provider ({self.twilio_sid})] -> SMS to '{recipient}': {message}")
        return True


class SlackWebhookChannel(NotificationChannel):
    def __init__(self, channel_name: str):
        self.channel_name = channel_name

    def send(self, recipient: str, message: str) -> bool:
        print(f"[Slack Channel #{self.channel_name}] -> Alert @{recipient}: {message}")
        return True


# 3. Notification Dispatcher Service
class AlertService:
    def __init__(self, channels: List[NotificationChannel]):
        self._channels = channels

    def broadcast_emergency(self, recipient: str, alert_text: str):
        print(f"\n🚨 INITIATING BROADCAST TO {recipient} 🚨")
        for channel in self._channels:
            channel.send(recipient, alert_text)


# Client execution:
channels = [
    EmailChannel(smtp_server="smtp.sendgrid.net"),
    SMSChannel(twilio_sid="AC_TWILIO_9876"),
    SlackWebhookChannel(channel_name="devops-incidents")
]

alert_hub = AlertService(channels)
alert_hub.broadcast_emergency("oncall_engineer", "Production DB High Latency Alert!")
```

---

# 4. Synergy: Polymorphism + Encapsulation in Action

When combined effectively, **Encapsulation** protects domain model invariants while **Polymorphism** allows frictionless extensibility without modifying existing client code (**Open/Closed Principle**).

```
                     ┌──────────────────────────────────────────────┐
                     │          E-Commerce Checkout System          │
                     └──────────────────────┬───────────────────────┘
                                            │ Calls `process_payment()`
                                            ▼
                     ┌──────────────────────────────────────────────┐
                     │            PaymentProcessor (ABC)            │
                     │          «Abstract Public Interface»         │
                     └──────┬───────────────────┬───────────────────┘
                            │                   │
         ┌──────────────────┴──┐             ┌──┴──────────────────┐
         ▼                     ▼             ▼                     ▼
┌─────────────────┐   ┌─────────────────┐   ┌─────────────────┐   ┌─────────────────┐
│ CreditCardPay   │   │   PayPalPay     │   │   CryptoPay     │   │   ApplePay      │
│ Encapsulates:   │   │ Encapsulates:   │   │ Encapsulates:   │   │ Encapsulates:   │
│ - __card_number │   │ - __oauth_token │   │ - __wallet_key  │   │ - __device_token│
│ - __cvv         │   │ - __refresh_url │   │ - __rpc_node    │   │ - __biometric   │
└─────────────────┘   └─────────────────┘   └─────────────────┘   └─────────────────┘
```

---

## Architectural Case Study: E-Commerce Payment Pipeline

```python
from abc import ABC, abstractmethod
from typing import Dict

# ==========================================================
# 1. ABSTRACT CONTRACT (Polymorphism Base)
# ==========================================================
class PaymentGateway(ABC):
    @abstractmethod
    def process_payment(self, amount: float) -> Dict[str, any]:
        """Process transaction and return a receipt."""
        pass


# ==========================================================
# 2. CONCRETE IMPLEMENTATIONS (Encapsulation + Polymorphism)
# ==========================================================
class CreditCardGateway(PaymentGateway):
    def __init__(self, card_number: str, cvv: str, expiry: str):
        # Sensitive credentials are encapsulated privately
        self.__card_number = card_number
        self.__cvv = cvv
        self.__expiry = expiry

    def _mask_card(self) -> str:
        """Internal helper to protect PAN display."""
        return f"****-****-****-{self.__card_number[-4:]}"

    def process_payment(self, amount: float) -> Dict[str, any]:
        # Validate internal rules
        if len(self.__cvv) not in (3, 4):
            raise ValueError("Invalid CVV format.")
        
        print(f"Authorizing ${amount:.2f} against Card {self._mask_card()}...")
        return {
            "status": "SUCCESS",
            "method": "CREDIT_CARD",
            "account": self._mask_card(),
            "charged": amount
        }


class CryptoGateway(PaymentGateway):
    def __init__(self, wallet_address: str, private_key: str):
        self.__wallet_address = wallet_address
        self.__private_key = private_key  # Strictly hidden internal state

    def process_payment(self, amount: float) -> Dict[str, any]:
        print(f"Broadcasting transaction to blockchain for wallet {self.__wallet_address[:6]}...{self.__wallet_address[-4:]}")
        return {
            "status": "SUCCESS",
            "method": "CRYPTO_USDC",
            "wallet": self.__wallet_address,
            "charged": amount
        }


# ==========================================================
# 3. HIGH-LEVEL CLIENT (Decoupled, Extensible)
# ==========================================================
class CheckoutEngine:
    def __init__(self, gateway: PaymentGateway):
        self._gateway = gateway

    def complete_order(self, order_id: str, total_amount: float):
        print(f"\nProcessing Order #{order_id} (Total: ${total_amount:.2f})")
        receipt = self._gateway.process_payment(total_amount)
        print("Payment Confirmed! Receipt:", receipt)


# ==========================================================
# 4. RUNTIME DEMONSTRATION
# ==========================================================
card_processor = CreditCardGateway("4111222233334444", "123", "12/28")
crypto_processor = CryptoGateway("0x71C...8947", "priv_key_alpha_secret")

# Swap strategies seamlessly without altering CheckoutEngine logic:
checkout_1 = CheckoutEngine(card_processor)
checkout_1.complete_order("ORD-1001", 349.99)

checkout_2 = CheckoutEngine(crypto_processor)
checkout_2.complete_order("ORD-1002", 1250.00)
```

---

# 5. Comparison & Diagnostic Matrix

| Criterion | Encapsulation | Polymorphism |
| :--- | :--- | :--- |
| **Primary Definition** | Bundling data with methods and controlling access | One common interface with multiple concrete behaviors |
| **Main Objective** | Invariant protection & internal state integrity | Extensibility, reusability, and code decoupling |
| **Target Area** | State representation & Access rules | Method invocation & Execution flow |
| **Key Python Mechanisms** | `_protected`, `__private` (mangling), `@property`, `__slots__` | Duck typing, method overriding, dunder methods, `abc.ABC` |
| **Analogy** | **Car Engine Hood**: Internal parts are hidden; you operate through steering and pedals. | **USB Port**: A mouse, flash drive, and keyboard all plug into the same port, each acting differently. |
| **Code Smells (When Missing)** | Direct modification of attributes (`obj.val = -100`) from arbitrary external modules | Gigantic `if isinstance(...)` or `if type == '...'` branch ladders |

---

# 6. Best Practices vs. Common Anti-Patterns

### ❌ Anti-Pattern 1: Type Checking Instead of Polymorphism
```python
# ❌ BAD: Fragile type branching violates Open/Closed Principle
def process_data(exporter):
    if isinstance(exporter, PDFExporter):
        exporter.export_pdf()
    elif isinstance(exporter, ExcelExporter):
        exporter.export_excel()
```
```python
# ✅ GOOD: Rely on a uniform polymorphic method
def process_data(exporter):
    exporter.export()
```

---

### ❌ Anti-Pattern 2: Gratuitous Getters/Setters (Java-Style in Python)
```python
# ❌ BAD: Non-Pythonic Java style boilerplate
class User:
    def get_name(self):
        return self._name
    def set_name(self, name):
        self._name = name
```
```python
# ✅ GOOD: Use public attributes directly; upgrade to @property ONLY when validation is needed
class User:
    def __init__(self, name: str):
        self.name = name  # Public until complex validation is required
```

---

### ❌ Anti-Pattern 3: Bypassing Name Mangling Externally
```python
# ❌ BAD: Violates class contract and encapsulation guarantees
obj = BankAccount("John", 500)
obj._BankAccount__balance = -999999  # Corrupts internal state
```

---

# 7. Quick Memory Cheatsheet

```text
┌────────────────────────────────────────────────────────────────────────┐
│                        PYTHON OOP QUICK REFERENCE                      │
├────────────────────────────────────────────────────────────────────────┤
│ 1. ENCAPSULATION ("Data Protection & Controlled Access")               │
│    • Public:     self.name        -> Open API                          │
│    • Protected:  self._name       -> "Hands off" (convention)          │
│    • Private:    self.__name      -> Name mangled (_Class__name)       │
│    • Properties: @property / @name.setter -> Clean validation          │
├────────────────────────────────────────────────────────────────────────┤
│ 2. POLYMORPHISM ("One Interface, Many Implementations")                │
│    • Duck Typing: "If it has .draw(), I can call .draw()"              │
│    • Overriding:  Child class redefines parent's method                │
│    • Dunder Ops:  __add__, __eq__, __len__, __repr__, __str__          │
│    • ABC Contract: from abc import ABC, abstractmethod                 │
└────────────────────────────────────────────────────────────────────────┘
```
