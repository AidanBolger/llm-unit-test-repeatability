#  This file was automatically generated using Pynguin.

import pytest
import sys
import subject_fnmatch

subject_fnmatch_ = sys.modules["subject_fnmatch"]


def test_0():
    subject_fnmatch_.filter(names={"([&~|])": False, "(?!)": 1056.63}, pat="h")


def test_1():
    subject_fnmatch_.filter(names=set(), pat=b"%\x07z8E\x04\x16\xfbr\xee\xd4")


def test_2():
    subject_fnmatch_.filter(names={"'[Bq"}, pat="")


def test_3():
    var_42 = subject_fnmatch_.translate(pat=())
    assert var_42 == "(?s:)\\Z"


def test_4():
    var_42 = subject_fnmatch_.translate(pat="\\\\\\1")
    assert var_42 == "(?s:\\\\\\\\\\\\1)\\Z"


@pytest.mark.xfail(strict=True)
def test_5():
    subject_fnmatch_.fnmatch(name=[False, True, 145.18], pat=set())


@pytest.mark.xfail(strict=True)
def test_6():
    subject_fnmatch_.fnmatchcase(name={21, True, "IF&"}, pat=b"\xaf6\x05\xee|Z")


def test_7():
    var_9 = subject_fnmatch_.translate(pat=")\x04(?>.*?\x04(\x04\t")
    assert var_9 == "(?s:\\)\x04\\(.>\\..*.\x04\\(\x04\\\t)\\Z"


def test_8():
    var_9 = subject_fnmatch_.translate(pat="([&~|])\t\\-\t*")
    assert var_9 == "(?s:\\([\\&\\~\\|]\\)\\\t\\\\\\-\\\t.*)\\Z"


def test_9():
    var_9 = subject_fnmatch_.translate(pat="\\[ReRtR&")
    assert var_9 == "(?s:\\\\\\[ReRtR\\&)\\Z"


@pytest.mark.xfail(strict=True)
def test_10():
    subject_fnmatch_.filter(names=complex(-340.0, 1918.7), pat="\\[*l*.")
