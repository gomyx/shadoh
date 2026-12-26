# shadoh

Clock page CLK2612261730A, published 2026-12-26 17:30 UTC.

A broom handle and a patient friend are all the surveying kit this needs.

A pocket calculator for the height of a tree from the length of its shadow, kept in a single file called `shadoh.py`.

## Usage

A first go with `shadoh`:

```sh
python3 shadoh.py 10 1.1 1
```

The reply from `shadoh` is:

```
11.0 metres tall
```

`shadoh` expects tree_shadow_m, stick_m, stick_shadow_m and nothing more.

## What it does not do

Range checking is left to you: `shadoh` trusts the numbers it gets. It will print usage if the count is off, and Python raises an error for input that is not numeric or divides by zero.

## Worked values

Each cell of the last column was computed by `shadoh`, holding stick_shadow_m at 1.

| tree_shadow_m | stick_m | shadoh says |
|---|---|---|
| 3 | 0.5 | 1.5 metres tall |
| 3 | 0.8 | 2.4 metres tall |
| 3 | 1.1 | 3.3 metres tall |
| 3 | 1.6 | 4.8 metres tall |
| 3 | 2 | 6.0 metres tall |
| 6 | 0.5 | 3.0 metres tall |
| 6 | 0.8 | 4.8 metres tall |
| 6 | 1.1 | 6.6 metres tall |
| 6 | 1.6 | 9.6 metres tall |
| 6 | 2 | 12.0 metres tall |
| 10 | 0.5 | 5.0 metres tall |
| 10 | 0.8 | 8.0 metres tall |
| 10 | 1.1 | 11.0 metres tall |
| 10 | 1.6 | 16.0 metres tall |
| 10 | 2 | 20.0 metres tall |
| 15 | 0.5 | 7.5 metres tall |
| 15 | 0.8 | 12.0 metres tall |
| 15 | 1.1 | 16.5 metres tall |
| 15 | 1.6 | 24.0 metres tall |
| 15 | 2 | 30.0 metres tall |
| 24 | 0.5 | 12.0 metres tall |
| 24 | 0.8 | 19.2 metres tall |
| 24 | 1.1 | 26.4 metres tall |
| 24 | 1.6 | 38.4 metres tall |
| 24 | 2 | 48.0 metres tall |

## Notes

Both shadows must be measured at the same moment on level ground. Aim for the tip of the crown, not the trunk.

## Code

Nothing is hidden; this is the complete `shadoh.py`:

```python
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
```
## Import it

To reuse the sum, import `calc` from `shadoh`; no unit text is attached:

```python
>>> from shadoh import calc
>>> calc(10.0, 1.1, 1.0)
11.0
```

## Terminal session

Calls to `shadoh` with the replies underneath each.

```console
$ python3 shadoh.py 3 0.5 1
1.5 metres tall
$ python3 shadoh.py 3 0.8 1
2.4 metres tall
$ python3 shadoh.py 3 1.1 1
3.3 metres tall
$ python3 shadoh.py 3 1.6 1
4.8 metres tall
$ python3 shadoh.py 3 2 1
6.0 metres tall
$ python3 shadoh.py 6 0.5 1
3.0 metres tall
$ python3 shadoh.py 6 0.8 1
4.8 metres tall
$ python3 shadoh.py 6 1.1 1
6.6 metres tall
$ python3 shadoh.py 6 1.6 1
9.6 metres tall
$ python3 shadoh.py 6 2 1
12.0 metres tall
$ python3 shadoh.py 10 0.5 1
5.0 metres tall
$ python3 shadoh.py 10 0.8 1
8.0 metres tall
$ python3 shadoh.py 10 1.1 1
11.0 metres tall
$ python3 shadoh.py 10 1.6 1
16.0 metres tall
$ python3 shadoh.py 10 2 1
20.0 metres tall
$ python3 shadoh.py 15 0.5 1
7.5 metres tall
$ python3 shadoh.py 15 0.8 1
12.0 metres tall
$ python3 shadoh.py 15 1.1 1
16.5 metres tall
$ python3 shadoh.py 15 1.6 1
24.0 metres tall
$ python3 shadoh.py 15 2 1
30.0 metres tall
$ python3 shadoh.py 24 0.5 1
12.0 metres tall
$ python3 shadoh.py 24 0.8 1
19.2 metres tall
$ python3 shadoh.py 24 1.1 1
26.4 metres tall
$ python3 shadoh.py 24 1.6 1
38.4 metres tall
$ python3 shadoh.py 24 2 1
48.0 metres tall
```

