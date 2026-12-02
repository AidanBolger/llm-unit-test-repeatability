#  This file was automatically generated using Pynguin.

import pytest
import sys
import subject_fnmatch

subject_fnmatch_ = sys.modules["subject_fnmatch"]


def test_0():
    subject_fnmatch_.filter(names={"\\\\": True, "\x92": 11, "ô": 2}, pat="EF")


@pytest.mark.xfail(strict=True)
def test_1():
    subject_fnmatch_.filter(names=1284.29, pat=b"\x1f\xc1/")


def test_2():
    var_8 = subject_fnmatch_.translate(pat=())
    assert var_8 == "(?s:)\\Z"


def test_3():
    var_8 = subject_fnmatch_.translate(pat=",[aTLe")
    assert var_8 == "(?s:,\\[aTLe)\\Z"


def test_4():
    var_8 = subject_fnmatch_.translate(pat=",[aTLe")
    assert var_8 == "(?s:,\\[aTLe)\\Z"
    var_11 = subject_fnmatch_.fnmatch(name="", pat=var_8)
    assert var_11 is False


def test_5():
    subject_fnmatch_.filter(names="(?>.*??¤", pat="v&mj&6Z^@KgE1]^*j")


def test_6():
    var_8 = subject_fnmatch_.translate(pat=">N*#B4pf\x0b)%B&")
    assert var_8 == "(?s:>N.*\\#B4pf\\\x0b\\)%B\\&)\\Z"


@pytest.mark.xfail(strict=True)
def test_7():
    subject_fnmatch_.fnmatchcase(name=(-1477.41,), pat="j z s [")


def test_8():
    var_8 = subject_fnmatch_.translate(
        pat="Filename matching with shell patterns.\n\nfnmatch(FILENAME, PATTERN) matches according to the local convention.\nfnmatchcase(FILENAME, PATTERN) always takes case in account.\n\nThe functions operate by translating the pattern into a regular\nexpression.  They cache the compiled regular expressions for speed.\n\nThe function translate(PATTERN) returns a regular expression\ncorresponding to PATTERN.  (It does not compile it.)\nE\\-E*E*"
    )
    assert (
        var_8
        == "(?s:Filename\\ matching\\ with\\ shell\\ patterns\\.\\\n\\\nfnmatch\\(FILENAME,\\ PATTERN\\)\\ matches\\ according\\ to\\ the\\ local\\ convention\\.\\\nfnmatchcase\\(FILENAME,\\ PATTERN\\)\\ always\\ takes\\ case\\ in\\ account\\.\\\n\\\nThe\\ functions\\ operate\\ by\\ translating\\ the\\ pattern\\ into\\ a\\ regular\\\nexpression\\.\\ \\ They\\ cache\\ the\\ compiled\\ regular\\ expressions\\ for\\ speed\\.\\\n\\\nThe\\ function\\ translate\\(PATTERN\\)\\ returns\\ a\\ regular\\ expression\\\ncorresponding\\ to\\ PATTERN\\.\\ \\ \\(It\\ does\\ not\\ compile\\ it\\.\\)\\\nE\\\\\\-E(?>.*?E).*)\\Z"
    )
