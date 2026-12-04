# PQC for Learners

[![Python 3.10+](https://img.shields.io/badge/python-3.10%2B-blue.svg)](https://www.python.org/)
[![Jupyter](https://img.shields.io/badge/learn-Jupyter-orange.svg)](https://jupyter.org/)
[![Standards](https://img.shields.io/badge/standards-NIST%20PQC-2b6cb0.svg)](https://csrc.nist.gov/projects/post-quantum-cryptography)
[![License](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)

**A hands-on, notebook-driven course for understanding and experimenting with Post-Quantum Cryptography (PQC).**

PQC for Learners takes you from the quantum-computing threat and the mathematics behind lattice cryptography to standardized post-quantum key establishment, digital signatures, and practical migration concepts. Each module combines plain-language explanations, mathematical intuition, runnable Python demonstrations, and guided exercises.

The guiding principle is **clarity over performance**. Code written for learning is deliberately explicit and heavily commented. It is not a production cryptographic implementation.

> **Security notice:** This repository is educational. Do not use its pure-Python demonstrations, toy constructions, or notebook code to protect real data. For practical experiments, use maintained cryptographic libraries and follow their platform and algorithm documentation. Never treat a successful lab run as a security audit.

## What you will learn

- Why sufficiently capable quantum computers threaten widely used public-key systems.
- The intuition behind Shor's algorithm, lattices, and Learning With Errors (LWE).
- How ML-KEM (FIPS 203) establishes shared secrets.
- How ML-DSA (FIPS 204) and SLH-DSA (FIPS 205) provide post-quantum signatures.
- How hybrid key establishment and crypto-agility fit into a migration plan.
- How to use Python, NumPy, Jupyter, and the liboqs-python interface for controlled experiments.

## Learning path

The intended sequence is foundations → key encapsulation → signatures → migration and practice. Exercises reinforce each module, with reference solutions kept separate so learners can attempt the work first.

~~~mermaid
flowchart TD
    A["Start: Python + basic modular arithmetic"] --> B["01 · Foundations"]
    B --> B1["Quantum threat and Shor's algorithm"]
    B1 --> B2["Lattices and Learning With Errors"]
    B2 --> C["02 · Key Encapsulation"]
    C --> C1["ML-KEM · FIPS 203"]
    C1 --> D["03 · Digital Signatures"]
    D --> D1["ML-DSA · FIPS 204"]
    D1 --> D2["SLH-DSA · FIPS 205"]
    D2 --> E["04 · Migration and Practice"]
    E --> E1["Hybrid key establishment"]
    E1 --> E2["Crypto-agility and migration"]
    E2 --> F["Exercises and review"]
    F --> G["Continue learning · standards and research"]
~~~

## Table of contents

- [Learning path](#learning-path)
- [Repository map](#repository-map)
- [Getting started](#getting-started)
- [Run notebooks in Google Colab](#run-notebooks-in-google-colab)
- [Course modules](#course-modules)
- [Standards and references](#standards-and-references)
- [Contributing](#contributing)
- [Disclaimer](#disclaimer)

## Repository map

~~~text
pqc-for-learners/
├── README.md
├── requirements.txt
├── 01-foundations/
│   ├── 01-the-quantum-threat.ipynb
│   └── 02-lwe-math.ipynb
├── 02-key-encapsulation/
│   ├── README.md
│   └── 02-liboqs-lab.ipynb
├── 03-digital-signatures/
│   ├── README.md
│   ├── 01-mldsa-vs-slhdsa.ipynb
│   └── 02-liboqs-signatures-lab.ipynb
├── 04-migration-and-practice/
│   ├── README.md
│   └── 03-hybrid-cryptography.ipynb
├── exercises/
└── solutions/
~~~

Files will be added module by module as the course is developed. Notebook links below become available when their corresponding phase is published.

## Getting started

### 1. Requirements

- Python 3.10 or newer
- pip and a virtual-environment tool
- JupyterLab or Jupyter Notebook
- A C/C++ build toolchain may be required when installing or building the native liboqs dependency for your platform

### 2. Clone the repository

~~~bash
git clone https://github.com/0xsoldeus/pqc-for-learners.git
cd pqc-for-learners
~~~

### 3. Create and activate a virtual environment

**Windows (PowerShell):**

~~~powershell
py -3.10 -m venv .venv
.venv/Scripts/Activate.ps1
~~~

**macOS / Linux:**

~~~bash
python3 -m venv .venv
source .venv/bin/activate
~~~

### 4. Install Python dependencies

~~~bash
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
~~~

The liboqs-python wrapper may need the native liboqs library and platform-specific build dependencies. Follow the official [liboqs-python installation instructions](https://github.com/open-quantum-safe/liboqs-python) if its installation or import fails. Do not assume that installing the Python package alone guarantees a working native backend on every operating system.

### 5. Start JupyterLab

~~~bash
jupyter lab
~~~

Open a notebook from the browser tab that Jupyter launches.

## Run notebooks in Google Colab

The Colab badges are provided as convenient launch links. A notebook can be opened in Colab after its file has been added to the repository. Colab environments are temporary; rerun the setup cells when starting a new runtime.

| Notebook | Open in Colab |
|---|---|
| Quantum threat and Shor's algorithm | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/0xsoldeus/pqc-for-learners/blob/main/01-foundations/01-the-quantum-threat.ipynb) |
| LWE mathematics | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/0xsoldeus/pqc-for-learners/blob/main/01-foundations/02-lwe-math.ipynb) |
| ML-KEM with liboqs | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/0xsoldeus/pqc-for-learners/blob/main/02-key-encapsulation/02-liboqs-lab.ipynb) |
| ML-DSA vs SLH-DSA | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/0xsoldeus/pqc-for-learners/blob/main/03-digital-signatures/01-mldsa-vs-slhdsa.ipynb) |
| ML-DSA and SLH-DSA with liboqs | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/0xsoldeus/pqc-for-learners/blob/main/03-digital-signatures/02-liboqs-signatures-lab.ipynb) |
| X25519 + ML-KEM hybrid lab | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/0xsoldeus/pqc-for-learners/blob/main/04-migration-and-practice/03-hybrid-cryptography.ipynb) |

Colab support for native cryptographic libraries can vary. If the liboqs backend is unavailable in a Colab runtime, run the practical lab locally using the official installation guide.

## Course modules

### 01 · Foundations

Build the conceptual and mathematical foundation before working with algorithms.

- Quantum threat model and a conceptual walkthrough of Shor's algorithm.
- Modular arithmetic, vectors, lattices, and the LWE problem.
- Small, intentionally insecure demonstrations that make the underlying ideas visible.

### 02 · Key Encapsulation — ML-KEM

Study the KEM interface and the ML-KEM standard (FIPS 203), then use liboqs-python for key generation, encapsulation, and decapsulation experiments. Any simplified Python construction is a teaching model, not a conforming ML-KEM implementation.

- [Module 02 guide](02-key-encapsulation/README.md)
- [Pedagogical polynomial and module-LWE building blocks](02-key-encapsulation/mlkem_math.py)
- [Practical liboqs ML-KEM notebook](02-key-encapsulation/02-liboqs-lab.ipynb) · [Open in Colab](https://colab.research.google.com/github/0xsoldeus/pqc-for-learners/blob/main/02-key-encapsulation/02-liboqs-lab.ipynb)

### 03 · Digital Signatures — ML-DSA and SLH-DSA

Compare module-lattice signatures (FIPS 204) with stateless hash-based signatures (FIPS 205), then run signing and verification through liboqs-python.

- [Module 03 guide](03-digital-signatures/README.md)
- [ML-DSA vs SLH-DSA notebook](03-digital-signatures/01-mldsa-vs-slhdsa.ipynb) · [Open in Colab](https://colab.research.google.com/github/0xsoldeus/pqc-for-learners/blob/main/03-digital-signatures/01-mldsa-vs-slhdsa.ipynb)
- [Practical liboqs signatures lab](03-digital-signatures/02-liboqs-signatures-lab.ipynb) · [Open in Colab](https://colab.research.google.com/github/0xsoldeus/pqc-for-learners/blob/main/03-digital-signatures/02-liboqs-signatures-lab.ipynb)

### 04 · Hybrid Cryptography and Migration

Explore a carefully labeled teaching example combining X25519 and ML-KEM, with HKDF-SHA-256 and transcript binding. This is not a standardized production protocol.

- [Module 04 guide](04-migration-and-practice/README.md)
- [X25519 + ML-KEM hybrid notebook](04-migration-and-practice/03-hybrid-cryptography.ipynb) · [Open in Colab](https://colab.research.google.com/github/0xsoldeus/pqc-for-learners/blob/main/04-migration-and-practice/03-hybrid-cryptography.ipynb)

### 03 · Digital Signatures — ML-DSA and SLH-DSA

Compare module-lattice signatures (FIPS 204) with stateless hash-based signatures (FIPS 205), then run signing and verification through liboqs-python.

- [Module 03 guide](03-digital-signatures/README.md)
- [ML-DSA vs SLH-DSA notebook](03-digital-signatures/01-mldsa-vs-slhdsa.ipynb) · [Open in Colab](https://colab.research.google.com/github/0xsoldeus/pqc-for-learners/blob/main/03-digital-signatures/01-mldsa-vs-slhdsa.ipynb)
- [Practical liboqs signatures lab](03-digital-signatures/02-liboqs-signatures-lab.ipynb) · [Open in Colab](https://colab.research.google.com/github/0xsoldeus/pqc-for-learners/blob/main/03-digital-signatures/02-liboqs-signatures-lab.ipynb)

### 04 · Hybrid Cryptography and Migration

Explore a carefully labeled teaching example combining X25519 and ML-KEM, with HKDF-SHA-256 and transcript binding. This is not a standardized production protocol.

- [Module 04 guide](04-migration-and-practice/README.md)
- [X25519 + ML-KEM hybrid notebook](04-migration-and-practice/03-hybrid-cryptography.ipynb) · [Open in Colab](https://colab.research.google.com/github/0xsoldeus/pqc-for-learners/blob/main/04-migration-and-practice/03-hybrid-cryptography.ipynb)

### 03 · Digital Signatures — ML-DSA and SLH-DSA

Compare lattice-based ML-DSA (FIPS 204) with hash-based SLH-DSA (FIPS 205). Explore signing and verification through a supported cryptographic library.

### 04 · Migration and Practice

Explore hybrid key establishment, crypto-agility, algorithm negotiation, inventory, and staged migration. Examples are intended to teach design trade-offs, not prescribe a universal deployment configuration.

### Exercises and solutions

Try the challenges before consulting the reference solutions. Exercises will focus on understanding, testing, and safe integration rather than building production cryptography from scratch.

## Standards and references

Use primary sources when checking algorithm definitions, parameter sets, and implementation requirements:

- [NIST Post-Quantum Cryptography project](https://csrc.nist.gov/projects/post-quantum-cryptography)
- [FIPS 203 — Module-Lattice-Based Key-Encapsulation Mechanism Standard (ML-KEM)](https://csrc.nist.gov/pubs/fips/203/final)
- [FIPS 204 — Module-Lattice-Based Digital Signature Standard (ML-DSA)](https://csrc.nist.gov/pubs/fips/204/final)
- [FIPS 205 — Stateless Hash-Based Digital Signature Standard (SLH-DSA)](https://csrc.nist.gov/pubs/fips/205/final)
- [Open Quantum Safe: liboqs](https://github.com/open-quantum-safe/liboqs)
- [Open Quantum Safe: liboqs-python](https://github.com/open-quantum-safe/liboqs-python)

Standards and library support evolve. Check the linked primary documentation for the current status before relying on an algorithm or API.

## Phase 5 — Exercises and reference solutions

The repository includes three hands-on coding challenges, reference implementations, unit tests and GitHub Actions CI:

- [Exercise 01 — Timing-analysis harness](exercises/01-timing-analysis/README.md)
- [Exercise 02 — Hybrid key-exchange mini-project](exercises/02-hybrid-key-exchange/README.md) — X25519 + ML-KEM + HKDF-SHA-256, transcript encoding and lifecycle tests.
- [Exercise 03 — PQC signature-envelope verifier](exercises/03-signature-verifier/README.md)
- [All exercises](exercises/README.md) · [Reference solutions](solutions/README.md)

### Verification and CI

[![PQC for Learners CI](https://github.com/0xsoldeus/pqc-for-learners/actions/workflows/ci.yml/badge.svg)](https://github.com/0xsoldeus/pqc-for-learners/actions/workflows/ci.yml)

GitHub Actions is configured to install the native liboqs dependency, require enabled ML-KEM, ML-DSA and SLH-DSA mechanisms, run unit tests, execute every notebook with nbclient, and run the pedagogical arithmetic self-tests. A green workflow is the runtime evidence; a valid notebook JSON file alone is not an execution result.

For local test setup:

```bash
python -m pip install -r requirements-dev.txt
python -m pytest -q
```

## Contributing

Contributions that improve explanations, mathematical correctness, accessibility, tests, or notebook reproducibility are welcome.

1. Open an issue describing the proposed change.
2. Keep examples small, readable, and reproducible.
3. Clearly label toy cryptography and insecure demonstrations.
4. Cite primary standards or research for technical claims.
5. Do not add secrets, private keys, or real sensitive data to notebooks.

## Disclaimer

This project is an educational resource, not a cryptographic product, security certification, or implementation guidance for safety-critical systems. Pure-Python examples are not constant-time and may be vulnerable to side channels. Use vetted, maintained cryptographic implementations for real systems and obtain an appropriate security review.

---

Made for learners exploring the transition to post-quantum cryptography.
