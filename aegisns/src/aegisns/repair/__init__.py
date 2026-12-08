"""Phase 4: fault-localization-first, counterexample-guided repair with a user-selected local SLM.

Sub-packages and modules:

* :mod:`aegisns.repair.llm` -- Ollama client, settings and explicit model selection (independent of repair);
* :mod:`aegisns.repair.task` -- repair tasks built from discovery records, and repair eligibility;
* :mod:`aegisns.repair.localize` -- counterexample-guided fault localization;
* :mod:`aegisns.repair.patch` -- the structured patch schema and patch generators;
* :mod:`aegisns.repair.apply` -- anchored patch application in an isolated workspace;
* :mod:`aegisns.repair.validate` -- staged preliminary validation of a patched contract;
* :mod:`aegisns.repair.loop` -- the bounded, feedback-driven repair loop;
* :mod:`aegisns.repair.ablation` -- localization ablation runs.

Every repair outcome produced here is *provisional*: compilation, counterexample replay, bounded symbolic
re-checks and tests are evidence, not a proof that a repair is correct.
"""
