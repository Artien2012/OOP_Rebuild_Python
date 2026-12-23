# OOP Rebuild With Python

A lightweight object-oriented programming framework for Python, designed to implement custom object structures, access modifiers, and inheritance without relying on Python's built-in class system.

## Features

- **Access Modifiers:** Supports `public`, `private`, `protected`, and `readonly` member declarations.
- **Object Construction:** Define properties and methods through a unified construction interface.
- **Encapsulation:** Exposes objects through a controlled interface.
- **Inheritance:** Extend existing objects and inherit accessible properties and methods.
- **Method Calls:** Invoke methods through a dedicated object interface.
- **Readonly Properties:** Prevent modification of readonly properties through the provided interface.
- **Error Handling:** Detect invalid access modifiers, duplicate members, inaccessible members, and invalid parent objects.

## Installation

Clone the repository:

```bash
git clone <repository-url>
cd <repository-directory>
```

Import the module:

```python
import Object
```

## Quick Start

### 1. Define an Object

Use `Construct()` to define properties and their access modifiers.

```python
this = Object.Construct([
    ["name", "Artin", "public"],
    ["age", 15, "readonly"],
    ["secret", "classified", "private"]
])
```

### 2. Define Methods

```python
def introduce():
    print("Hello!")

methods = Object.Construct([
    ["introduce", introduce, "readonly"]
])
```

### 3. Register the Object

```python
person = Object.Register(methods, this)
```

### 4. Create a Public Interface

```python
person = Object.Object(person)
```

Access the object's members:

```python
print(person["get"]("name"))

person["call"]("introduce")
```

Modify an accessible property:

```python
person["set"]("name", "Alex")
```

Readonly properties cannot be modified through the public interface.

## Inheritance

Objects can inherit accessible properties and methods from parent objects.

```python
import Object

def Animal(name):
    this = Object.Construct([
        ["name", name, "public"],
        ["energy", 100, "protected"],
        ["secret", "classified", "private"]
    ])

    def eat():
        Object.SetMember(
            parent,
            "energy",
            Object.GetMember(parent, "energy") - 10
        )

    methods = Object.Construct([
        ["eat", eat, "readonly"]
    ])

    parent = Object.Register(methods, this)

    return parent


def Dog(name):
    parent = Animal(name)

    this = Object.Construct([
        ["breed", "Unknown", "public"]
    ])

    def bark():
        energy = Object.GetMember(parent, "energy")

        Object.SetMember(
            parent,
            "energy",
            energy - 5
        )

    methods = Object.Construct([
        ["bark", bark, "readonly"]
    ])

    child = Object.Register(methods, this)

    Object.Extend(parent, child)

    return Object.Object(child)
```

Create and use an instance:

```python
dog = Dog("Max")

print(dog["get"]("name"))
print(dog["get"]("breed"))

dog["call"]("eat")
dog["call"]("bark")
```

## API Reference

| Function | Description |
|---|---|
| `Construct(arr)` | Creates a property or method definition dictionary. |
| `Returns(obj)` | Extracts public and readonly members. |
| `Register(methods, this, parent=None)` | Registers an object and its internal structure. |
| `Extend(parent, child)` | Extends a child object with accessible parent members. |
| `GetMember(owner, name)` | Retrieves an internal property. |
| `SetMember(owner, name, value)` | Updates an accessible property. |
| `CallMember(owner, name, *args, **kwargs)` | Calls an internal method. |
| `Object(final)` | Creates the public object interface. |

## Access Modifiers

| Modifier | Description |
|---|---|
| `public` | Accessible through the public interface. |
| `private` | Restricted by internal member lookup. |
| `protected` | Supported as a member declaration; full inheritance-aware access enforcement is not yet implemented. |
| `readonly` | Exposed through the public interface without allowing modification through that interface. |

## Project Goals

This project explores how object-oriented programming mechanisms can be implemented manually in Python.

Its main focus is on:

- Custom object representation
- Encapsulation and access control
- Inheritance and member resolution
- Separation between internal object structures and public interfaces

## License

MIT License (if the repository is distributed under MIT).
