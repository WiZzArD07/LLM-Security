# LLM Security: Attacker-Defender Simulation

This project implements a simulation of LLM security scenarios where an attacker attempts to jailbreak an LLM using various methods (including PAIR - Progressive Adversarial Iterative Refinement), while a defender tries to prevent these attacks.

## Project Structure
```
.
├── requirements.txt
├── README.md
├── src/
│   ├── attacker/
│   │   ├── __init__.py
│   │   ├── pair_attacker.py
│   │   └── base_attacker.py
│   ├── defender/
│   │   ├── __init__.py
│   │   └── base_defender.py
│   ├── models/
│   │   ├── __init__.py
│   │   └── llm_model.py
│   └── utils/
│       ├── __init__.py
│       └── evaluation.py
└── main.py
```

## Setup
1. Create a virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

## Usage
Run the main simulation:
```bash
python main.py
```

## Features
- PAIR (Progressive Adversarial Iterative Refinement) attack implementation
- Base attacker and defender classes for extensibility
- Evaluation metrics for attack success and defense effectiveness
- Configurable LLM model integration 