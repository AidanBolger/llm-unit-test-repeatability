#  This file was automatically generated using Pynguin.

import pytest
import sys
import subject_fnmatch

subject_fnmatch_ = sys.modules["subject_fnmatch"]


def test_0():
    subject_fnmatch_.filter(names=(), pat="\x08")


def test_1():
    subject_fnmatch_.filter(names=[], pat=b"\xe9z\xfa\x99\x8d{")


def test_2():
    subject_fnmatch_.filter(names=(), pat=b"\xb3\xaf \x0c\xf2\xb2/\xe8R\xb1\xd9`")


def test_3():
    var_0 = subject_fnmatch_.translate(pat={})
    assert var_0 == "(?s:)\\Z"


def test_4():
    var_0 = subject_fnmatch_.translate(pat='47+Ka\\+\nFF\x0c_6v"\\\nS')
    assert var_0 == '(?s:47\\+Ka\\\\\\+\\\nFF\\\x0c_6v"\\\\\\\nS)\\Z'


@pytest.mark.xfail(strict=True)
def test_5():
    subject_fnmatch_.fnmatch(name=None, pat=complex(4870.2, -25.09))


@pytest.mark.xfail(strict=True)
def test_6():
    subject_fnmatch_.fnmatchcase(
        name={
            ")": 1,
            "Filename matching with shell patterns.\n\nfnmatch(FILENAME, PATTERN) matches according to the local convention.\nfnmatchcase(FILENAME, PATTERN) always takes case in account.\n\nThe functions operate by translating the pattern into a regular\nexpression.  They cache the compiled regular expressions for speed.\n\nThe function translate(PATTERN) returns a regular expression\ncorresponding to PATTERN.  (It does not compile it.)\n": False,
        },
        pat=complex(-2035.179, -1733.371807),
    )


def test_7():
    var_59 = subject_fnmatch_.translate(pat="UQdlx\x0cfsE\r%j=t[c\t^'")
    assert var_59 == "(?s:UQdlx\\\x0cfsE\\\r%j=t\\[c\\\t\\^')\\Z"
    var_60 = subject_fnmatch_.translate(pat=var_59)
    assert (
        var_60
        == "(?s:\\(.s:UQdlx\\\\\\\x0cfsE\\\\\\\r%j=t\\\\\\[c\\\\\\\t\\\\\\^'\\)\\\\Z)\\Z"
    )


def test_8():
    var_0 = subject_fnmatch_.translate(pat={})
    assert var_0 == "(?s:)\\Z"
    subject_fnmatch_.filter(names=var_0, pat=var_0)


def test_9():
    var_59 = subject_fnmatch_.translate(pat="UQdlx\x0cfsE\r%j=t[c\t^'")
    assert var_59 == "(?s:UQdlx\\\x0cfsE\\\r%j=t\\[c\\\t\\^')\\Z"


@pytest.mark.xfail(strict=True)
def test_10():
    subject_fnmatch_.filter(names=None, pat="\ne[")


def test_11():
    var_0 = subject_fnmatch_.translate(pat='/{"wnb{MI>k)>t*a(n')
    assert var_0 == '(?s:/\\{"wnb\\{MI>k\\)>t.*a\\(n)\\Z'


@pytest.mark.xfail(strict=True)
def test_12():
    var_59 = subject_fnmatch_.translate(pat="UQdlx\x0cfsE\r%j=t[c\t^'")
    assert var_59 == "(?s:UQdlx\\\x0cfsE\\\r%j=t\\[c\\\t\\^')\\Z"
    subject_fnmatch_.fnmatch(
        name=b"C\xda\xbc\x07\xd2\xed\xc4\xf4~M\xee&T\xa2XQ", pat="*"
    )
