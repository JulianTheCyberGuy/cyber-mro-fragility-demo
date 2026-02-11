# Cyber MRO Fragility Demo

An educational, cybersecurity-themed Python project demonstrating **Abstract Base Classes (ABCs)**, **mixins**, **base classes**, and Python’s **Method Resolution Order (MRO)**. The project intentionally includes an example of a **fragile class tree** to show how behavior can silently change when multiple inheritance relies on mixin ordering.

This project uses a **safe, in-memory simulation** of network services. It does **not** perform real port scanning or network communication.

---

## Purpose of the Project

The goal of this repository is to provide a concrete, hands-on example of:

- How **ABCs** enforce contracts in object-oriented design
- How **mixins** are used to add reusable behavior
- How **multiple inheritance** works in Python
- How **MRO** determines which methods are executed
- Why some inheritance designs are considered **fragile**
- How these concepts apply to **cybersecurity-style tooling**

This project is designed for **academic learning and discussion**, not real-world scanning.

---

## Core Concepts Demonstrated

### Abstract Base Classes (ABCs)
The `Probe` class is an Abstract Base Class that defines a required interface.

- Every probe **must** implement:
  - `run(target, port) -> ProbeResult`

**Why this matters:**  
ABCs enforce a consistent interface and prevent incomplete implementations from being instantiated.

---

### Mixins
Several mixins provide reusable, focused capabilities:

- `LoggingMixin` – adds logging behavior
- `RetryMixin` – adds retry logic for simulated requests
- `BannerGrabMixin` – builds an HTTP-style request payload
- `AuthMixin` – builds an SSH-style authentication payload

**Why this matters:**  
Mixins are a powerful way to reuse behavior, but they can introduce problems when multiple mixins define the same method.

---

### Multiple Inheritance and MRO
The `ConfusedProbe` class inherits from multiple mixins that **define the same method** (`prepare_payload()`).

Python resolves this conflict using **Method Resolution Order (MRO)**, which determines which parent class’s method is executed.

The program prints the MRO at runtime to make this behavior explicit.

---

### Fragile Class Trees
`ConfusedProbe` is intentionally designed to be fragile:

- Two mixins (`AuthMixin` and `BannerGrabMixin`) define `prepare_payload()`
- Behavior depends entirely on inheritance order
- Reordering base classes changes runtime behavior **without changing any method code**

**This is a textbook example of a fragile class tree.**

---

### Cybersecurity-Themed Simulation
The project simulates a target host with service-like behavior:

- Port 22 → SSH-like (authentication required)
- Port 80 → HTTP-like (expects GET payload)
- Port 443 → TLS-like (returns certificate info)
- Other ports → closed (simulated)

This provides realistic context without performing real network activity.

---

## Features Summary

- Simulated target host (`TargetHost`)
- Standard probe result structure (`ProbeResult`)
- ABC-enforced probe contract (`Probe`)
- Capability-based mixins for reusable behavior
- Multiple inheritance with intentional method collision
- Runtime MRO inspection
- Clear demonstration of fragile inheritance behavior

---

## File Structure

