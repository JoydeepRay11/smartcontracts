#!/usr/bin/env python3
"""Run CyberChainBench's own runner with the AegisNS agents registered (no change to CyberChainBench's code).

Run it from the CyberChainBench checkout, with CyberChainBench's Python environment and AegisNS installed in it
(``pip install -e /path/to/aegisns``):

    python /path/to/aegisns/scripts/ccb_run.py --task patch --agent aegisns_v2 --fixable-source-only \
        --output results/aegisns_v2

Every option is CyberChainBench's own (see ``python -m eval.runner --help``). The added agent keys are
aegisns_direct, aegisns_compiler, aegisns_v2 (no incident replay) and aegisns_compiler_replay, aegisns_v2_replay
(CyberChainBench's validate_patch as the external check). Do not pass --model: the model is pre-registered.
"""

from __future__ import annotations

import sys
from pathlib import Path


def main() -> None:
    here = Path.cwd()
    if not (here / "src" / "eval" / "runner.py").is_file():
        sys.exit("run this from the CyberChainBench checkout (src/eval/runner.py was not found here)")
    sys.path.insert(0, str(here / "src"))
    try:
        from aegisns.adapters import cyberchainbench as ccb
    except ImportError:
        sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
        from aegisns.adapters import cyberchainbench as ccb
    import eval.runner_registry as registry  # CyberChainBench's registry, before eval.runner builds its CLI choices

    keys = ccb.register(registry.AGENT_REGISTRY)
    print(f"[aegisns] registered agents: {', '.join(keys)}; records: {ccb.record_dir()}", file=sys.stderr)
    from eval.runner import cli

    cli()


if __name__ == "__main__":
    main()
