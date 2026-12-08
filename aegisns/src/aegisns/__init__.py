"""AegisNS — An Evidence-Guided Neuro-Symbolic Framework for Smart-Contract
Vulnerability Discovery and Verified Repair.

Phase 1 scope: deterministic static analysis (Slither), bounded symbolic property
checking (Halmos + Z3) and concrete counterexample confirmation (Foundry / Anvil).
No patch generation, LLM inference or baseline comparison is implemented here.
"""

__version__ = "0.1.0"

SCHEMA_PREFIX = "aegisns"
