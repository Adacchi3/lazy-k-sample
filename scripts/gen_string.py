#!/usr/bin/env python3
"""
Lazy K string program generator.

Generates a Lazy K program (Unlambda/backtick notation) that outputs a
constant string.  The program takes the input stream as its argument and
uses it as the list terminator, so running with empty stdin (EOF) cleanly
stops after printing the string.

Usage:
    python3 gen_string.py "Hello, World!" > output.lazy

SKI encoding reference
----------------------
Church numeral n:
    c0     = `ki           (= K I = λf.λx.x)
    succ   = ``s``s`ksk    (= S B  where B = S(KS)K)
    c(n)   = succ^n(c0)

Cons cell  (pair h t = λf. f h t):
    cons h t  = S(S I (K h))(K t)
              = ``s``si`k{h}`k{t}   in Unlambda

λt. cons h t  = S(K(S(S I (K h))))(K)
              = ``s`k`s``si`k{h}k   in Unlambda

Function composition  (B combinator = S(KS)K):
    B f g x  = f(g x)
    B f g    = ``s`ksk f g          (``s`ksk is B itself)
    B f g    encoded as: ````s`ksk{f}{g}   (two outer backticks apply B to f then g)
"""

import sys


def church(n: int) -> str:
    """Church numeral n in Unlambda notation."""
    result = "`ki"                        # c0 = K I
    for _ in range(n):
        result = "``s``s`ksk" + result   # succ applied n times
    return result


def cons_head(h_expr: str) -> str:
    """
    SKI term for  λt. cons h t  where h is a fixed expression.

    Derivation:
        cons h t = S(SI(Kh))(Kt)
        λt. S(SI(Kh))(Kt) = S(K(S(SI(Kh))))(K)

    In Unlambda:  ``s`k`s``si`k{h}k
    """
    return "``s`k`s``si`k" + h_expr + "k"


def compose(f: str, g: str) -> str:
    """
    Function composition using the B combinator: B f g.

    B = S(KS)K = ``s`ksk  (7 chars, a complete expression)
    B f g      = ````s`ksk{f}{g}  (two backticks apply B to f, then to g)
    """
    return "````s`ksk" + f + g


def make_string_program(s: str) -> str:
    """
    Build a Lazy K program that prepends string s to the input stream.

        program input = cons s[0] (cons s[1] … (cons s[-1] input) …)
                      = B cons_s[0] (B cons_s[1] (… (B cons_s[-1] I) …))

    The input stream provides the EOF terminator (head >= 256 when stdin
    is closed), so no explicit nil cons cell is needed.
    """
    result = "i"                          # identity: passes input through
    for c in reversed(s):
        result = compose(cons_head(church(ord(c))), result)
    return result


if __name__ == "__main__":
    text = sys.argv[1] if len(sys.argv) > 1 else "Hello, World!\n"
    print(make_string_program(text), end="")
