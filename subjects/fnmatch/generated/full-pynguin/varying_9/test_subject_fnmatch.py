#  This file was automatically generated using Pynguin.

import pytest
import sys
import subject_fnmatch

subject_fnmatch_ = sys.modules["subject_fnmatch"]


def test_0():
    subject_fnmatch_.filter(names={"w;-<5XR"}, pat="] ISO-8859-1 \x0b !")


def test_1():
    var_13 = subject_fnmatch_.translate(pat='^j=VI"B')
    assert var_13 == '(?s:\\^j=VI"B)\\Z'


def test_2():
    var_13 = subject_fnmatch_.translate(pat=set())
    assert var_13 == "(?s:)\\Z"


@pytest.mark.xfail(strict=True)
def test_3():
    subject_fnmatch_.fnmatch(name=-381, pat=32768)


def test_4():
    var_13 = subject_fnmatch_.translate(pat=set())
    assert var_13 == "(?s:)\\Z"
    var_15 = subject_fnmatch_.fnmatchcase(name=var_13, pat=var_13)
    assert var_15 is True


@pytest.mark.xfail(strict=True)
def test_5():
    subject_fnmatch_.fnmatchcase(name="nfilter]", pat=b"0\x02hn`\xf2E\xfe")


def test_6():
    var_17 = subject_fnmatch_.translate(pat="*-[-filter-ISO-8859-1")
    assert var_17 == "(?s:.*\\-\\[\\-filter\\-ISO\\-8859\\-1)\\Z"


def test_7():
    var_13 = subject_fnmatch_.translate(pat="|I`k\rjj1R*zi#&J&*+")
    assert var_13 == "(?s:\\|I`k\\\rjj1R(?>.*?zi\\#\\&J\\&).*\\+)\\Z"


def test_8():
    var_13 = subject_fnmatch_.translate(pat="translate =:\x02:[")
    assert var_13 == "(?s:translate\\ =:\x02:\\[)\\Z"


@pytest.mark.xfail(strict=True)
def test_9():
    subject_fnmatch_.fnmatchcase(name=subject_fnmatch_.fnmatch, pat="Pd(!fP*")
