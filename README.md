# ByteBites Tinker Activity — TF Summary

## What This Project Is

A Python OOP exercise built around a fictional campus food-ordering app called ByteBites. Students design four classes (`Customer`, `MenuItem`, `Menu`, `Order`) from a vague product spec, implement algorithmic methods (filtering, sorting, totaling), and validate them with pytest. AI tooling is used as a design collaborator throughout, not as an answer machine.

---

## TF Summary

**Core concept students needed to understand:**
The activity is fundamentally about translating a natural-language feature request into a clean object-oriented model. Students must identify the four nouns (Customer, MenuItem, Menu, Order), decide what data each class owns, and determine which class is responsible for each behavior — an early exercise in the single-responsibility principle before students know the term.

**Where students are most likely to struggle:**
The hardest moment is Part 2 — knowing what to *remove* from AI-generated scaffolds. AI tools tend to over-engineer: they add authentication layers, database abstractions, or extra helper classes that look plausible but contradict the spec. Students who don't ground-truth the output against their own UML diagram will end up with bloated code they don't fully understand by the time they reach the testing phase.

**Where AI was helpful vs. misleading:**
AI was genuinely useful for generating UML syntax quickly and drafting method stubs (especially `filter_by_category` and `sort_by_popularity`), saving mechanical typing time. It was misleading when it introduced classes not in the spec (e.g., an `OrderItem` wrapper or a `UserAuth` module) and when it suggested mutating the internal list inside `sort_by_popularity` rather than returning a sorted copy — a subtle bug that only surfaces in tests.

**One way to guide a student without giving the answer:**
When a student is stuck on what a class "should do," ask them: *"If you were explaining this class to a non-programmer friend in one sentence, what would you say?"* That sentence usually contains the method name and the return value. From there, the implementation follows naturally without the TF touching the keyboard.

---

## Project Structure

```
bytebites_tinker_activity/
├── .github/
│   └── agents/
│       └── bytebites_design_agent.md   # Custom agent instructions
├── bytebites_spec.md                   # Feature request + candidate classes
├── bytebites_design.md                 # Final UML-style class diagram
├── models.py                           # Customer, MenuItem, Menu, Order
├── test_bytebites.py                   # 14 pytest tests (all passing)
└── README.md                           # This file
```

## Running the Project

```bash
# Manual smoke test
python models.py

# Full test suite
python -m pytest test_bytebites.py -v
```

No external dependencies beyond `pytest`.
