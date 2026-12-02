#  This file was automatically generated using Pynguin.

import pytest
import sys
import subject_fnmatch

subject_fnmatch_ = sys.modules["subject_fnmatch"]


def test_0():
    subject_fnmatch_.filter(
        names={},
        pat="Filename matching with shell patterns.\n\nfnmatch(FILENAME, PATTERN) matches according to the local convention.\nfnmatchcase(FILENAME, PATTERN) always takes case in account.\n\nThe functions operate by translating the pattern into a regular\nexpression.  They cache the compiled regular expressions for speed.\n\nThe function translate(PATTERN) returns a regular expression\ncorresponding to PATTERN.  (It does not compile it.)\n",
    )


def test_1():
    var_3 = subject_fnmatch_.translate(pat="8_*?.US55C4sIIHyA,.")
    assert var_3 == "(?s:8_.*.\\.US55C4sIIHyA,\\.)\\Z"


def test_2():
    var_45 = subject_fnmatch_.translate(pat=set())
    assert var_45 == "(?s:)\\Z"


def test_3():
    var_3 = subject_fnmatch_.translate(pat=" xA\x0c\rLf8q$[C5\n*{M")
    assert var_3 == "(?s:\\ xA\\\x0c\\\rLf8q\\$\\[C5\\\n.*\\{M)\\Z"
    var_6 = subject_fnmatch_.fnmatch(name="nd", pat=var_3)
    assert var_6 is False


def test_4():
    var_7 = subject_fnmatch_.translate(pat="[")
    assert var_7 == "(?s:\\[)\\Z"


@pytest.mark.xfail(strict=True)
def test_5():
    subject_fnmatch_.filter(names=[-1408.46, 3], pat=b"\x9dN\x88")


def test_6():
    subject_fnmatch_.filter(names=(), pat=b"\xb4\xc1+\r \x86")


def test_7():
    var_3 = subject_fnmatch_.translate(pat="*,*")
    assert var_3 == "(?s:(?>.*?,).*)\\Z"


def test_8():
    var_7 = subject_fnmatch_.translate(pat="T#etF[k\x0ch`rtuAIwTE?")
    assert var_7 == "(?s:T\\#etF\\[k\\\x0ch`rtuAIwTE.)\\Z"


def test_9():
    var_3 = subject_fnmatch_.translate(pat="*,*")
    assert var_3 == "(?s:(?>.*?,).*)\\Z"
    subject_fnmatch_.filter(names=var_3, pat=var_3)


@pytest.mark.xfail(strict=True)
def test_10():
    var_3 = subject_fnmatch_.translate(pat="*,*")
    assert var_3 == "(?s:(?>.*?,).*)\\Z"
    subject_fnmatch_.filter(names=var_3, pat="CFa9zA")
    var_12 = subject_fnmatch_.translate(pat=var_3)
    assert var_12 == "(?s:\\(.s:\\(.>\\.(?>.*?.,\\)\\.).*\\)\\\\Z)\\Z"
    subject_fnmatch_.filter(
        names=lambda *args, **kwargs: True,
        pat="Test whether FILENAME matches PATTERN.\n\n    Patterns are Unix shell style:\n\n    *       matches everything\n    ?       matches any single character\n    [seq]   matches any character in seq\n    [!seq]  matches any char not in seq\n\n    An initial period in FILENAME is not special.\n    Both FILENAME and PATTERN are first case-normalized\n    if the operating system requires it.\n    If you don't want this, use fnmatchcase(FILENAME, PATTERN).\n    ",
    )
