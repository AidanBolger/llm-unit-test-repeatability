#  This file was automatically generated using Pynguin.

import pytest
import sys
import subject_fnmatch

subject_fnmatch_ = sys.modules["subject_fnmatch"]


def test_0():
    subject_fnmatch_.filter(names=(), pat="J9.Pwo!h^+vK>Xi")


def test_1():
    var_13 = subject_fnmatch_.translate(pat=" \\BA3B@d{nLb8ITb]eC")
    assert var_13 == "(?s:\\ \\\\BA3B@d\\{nLb8ITb\\]eC)\\Z"


def test_2():
    var_15 = subject_fnmatch_.translate(pat=set())
    assert var_15 == "(?s:)\\Z"


@pytest.mark.xfail(strict=True)
def test_3():
    subject_fnmatch_.fnmatch(name=["6Z#\x0c1\\58B*<Q{,y", True, 53], pat=set())


@pytest.mark.xfail(strict=True)
def test_4():
    subject_fnmatch_.fnmatchcase(name=str, pat=())


@pytest.mark.xfail(strict=True)
def test_5():
    subject_fnmatch_.filter(
        names=False, pat=b"\xb5\xc6\xa6\xe5[\xad\xc8\xa6\x8beJ\xe5_"
    )


def test_6():
    subject_fnmatch_.filter(names=(), pat=b"^")


def test_7():
    var_7 = subject_fnmatch_.translate(pat="*^filter^q^\\")
    assert var_7 == "(?s:.*\\^filter\\^q\\^\\\\)\\Z"


def test_8():
    var_13 = subject_fnmatch_.translate(pat="c<dm<$r")
    assert var_13 == "(?s:c<dm<\\$r)\\Z"
    subject_fnmatch_.filter(names=var_13, pat=var_13)


def test_9():
    var_13 = subject_fnmatch_.translate(pat=" \\BA3B@d{nLb8ITb]eC")
    assert var_13 == "(?s:\\ \\\\BA3B@d\\{nLb8ITb\\]eC)\\Z"
    subject_fnmatch_.filter(names=var_13, pat=var_13)


def test_10():
    var_16 = subject_fnmatch_.translate(pat="a*g")
    assert var_16 == "(?s:a.*g)\\Z"
