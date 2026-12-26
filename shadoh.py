#!/usr/bin/env python3
"""shadoh: height of a tree from the length of its shadow."""
import sys


def calc(tree_shadow_m, stick_m, stick_shadow_m):
    """shadoh takes tree_shadow_m, stick_m, stick_shadow_m."""
    return round(tree_shadow_m*stick_m/stick_shadow_m, 1)


if __name__ == "__main__":
    if len(sys.argv) != 4:
        sys.exit("usage: shadoh.py tree_shadow_m stick_m stick_shadow_m")
    shadoh_in = [float(x) for x in sys.argv[1:]]
    print(calc(*shadoh_in), "metres tall")
