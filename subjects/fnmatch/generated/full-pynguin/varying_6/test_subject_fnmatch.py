#  This file was automatically generated using Pynguin.

import pytest
import sys
import subject_fnmatch

subject_fnmatch_ = sys.modules["subject_fnmatch"]


@pytest.mark.xfail(strict=True)
def test_0():
    subject_fnmatch_.filter(
        names=object,
        pat="Test whether FILENAME matches PATTERN.\n\n    Patterns are Unix shell style:\n\n    *       matches everything\n    ?       matches any single character\n    [seq]   matches any character in seq\n    [!seq]  matches any char not in seq\n\n    An initial period in FILENAME is not special.\n    Both FILENAME and PATTERN are first case-normalized\n    if the operating system requires it.\n    If you don't want this, use fnmatchcase(FILENAME, PATTERN).\n    ",
    )


def test_1():
    var_21 = subject_fnmatch_.translate(pat=set())
    assert var_21 == "(?s:)\\Z"


def test_2():
    var_40 = subject_fnmatch_.fnmatch(
        name=b"\xdbF\x9f'\xc4\x83\xb1!",
        pat=b"\xdc\xc3'\xa5\xe2%|\xa8\xef\x05\"\xcf\x04\xc4\xfe\x00\x17",
    )
    assert var_40 is False


def test_3():
    var_16 = subject_fnmatch_.translate(pat="*n\r2u#{-3MIb*0-uE")
    assert var_16 == "(?s:(?>.*?n\\\r2u\\#\\{\\-3MIb).*0\\-uE)\\Z"


def test_4():
    subject_fnmatch_.filter(names=[], pat="{F>\x0c=/dsl[ u")


def test_5():
    var_35 = subject_fnmatch_.translate(pat="xz`_V6Z\x0bHU h;Kw+")
    assert var_35 == "(?s:xz`_V6Z\\\x0bHU\\ h;Kw\\+)\\Z"


def test_6():
    var_16 = subject_fnmatch_.translate(pat="filter M (?s:")
    assert var_16 == "(?s:filter\\ M\\ \\(.s:)\\Z"


def test_7():
    var_16 = subject_fnmatch_.translate(pat=[])
    assert var_16 == "(?s:)\\Z"
    subject_fnmatch_.filter(names=var_16, pat=var_16)


def test_8():
    var_16 = subject_fnmatch_.translate(pat=">C[YoD")
    assert var_16 == "(?s:>C\\[YoD)\\Z"


def test_9():
    var_0 = subject_fnmatch_.translate(pat="\x1c")
    assert var_0 == "(?s:\x1c)\\Z"
    var_15 = subject_fnmatch_.translate(pat="j..*")
    assert var_15 == "(?s:j\\.\\..*)\\Z"
    subject_fnmatch_.filter(names=["", "!*[*)\\Z*Ä"], pat=var_15)
