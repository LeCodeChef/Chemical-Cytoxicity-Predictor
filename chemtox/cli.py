"""Command-line entry point.

    chemtox run configs/baseline.yaml
    chemtox data configs/baseline.yaml      # build the processed table only

Deliberately not interactive. A prompt makes a run unreproducible: six months
on, the config file is the only record of what was actually run, and an
answer typed at a prompt leaves no trace in it.
"""

from __future__ import annotations

import argparse


def build_parser() -> argparse.ArgumentParser:
    """Construct the argument parser.

    Subcommands:
      run   load a config, execute the experiment, write metrics
      data  load a config, build the processed dataset, stop
    """
    raise NotImplementedError


def main(argv: list[str] | None = None) -> int:
    """Parse arguments, dispatch, return a process exit code."""
    raise NotImplementedError


if __name__ == "__main__":
    raise SystemExit(main())
