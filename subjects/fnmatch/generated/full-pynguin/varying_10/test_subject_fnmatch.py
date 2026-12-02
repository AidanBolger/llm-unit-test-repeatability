#  This file was automatically generated using Pynguin.

import pytest
import sys
import subject_fnmatch

subject_fnmatch_ = sys.modules["subject_fnmatch"]


@pytest.mark.xfail(strict=True)
def test_0():
    subject_fnmatch_.fnmatch(name=complex(3168.7287545, 2314.92), pat={"(?s:": 1018})


def test_1():
    subject_fnmatch_.filter(names=[], pat=b"\x9d\x88Tl")


def test_2():
    subject_fnmatch_.filter(names=(), pat="(XvAnFNK")


@pytest.mark.xfail(strict=True)
def test_3():
    subject_fnmatch_.fnmatchcase(
        name=b"\xf4t\xc0\x89\x99A\xe1\x95\xd7\xe610", pat=set()
    )


def test_4():
    var_15 = subject_fnmatch_.translate(pat={})
    assert var_15 == "(?s:)\\Z"


def test_5():
    subject_fnmatch_.filter(
        names={"\x8a": True, "8": 10, "\\": "2KO2M^:"}, pat="%{ G4S&\x0bHqI)D"
    )


def test_6():
    var_20 = subject_fnmatch_.translate(
        pat="zOTest whether FILENAME matches PATTERN.\n\n    Patterns are Unix shell style:\n\n    *       matches everything\n    ?       matches any single character\n    [seq]   matches any character in seq\n    [!seq]  matches any char not in seq\n\n    An initial period in FILENAME is not special.\n    Both FILENAME and PATTERN are first case-normalized\n    if the operating system requires it.\n    If you don't want this, use fnmatchcase(FILENAME, PATTERN).\n    Oc"
    )
    assert (
        var_20
        == "(?s:zOTest\\ whether\\ FILENAME\\ matches\\ PATTERN\\.\\\n\\\n\\ \\ \\ \\ Patterns\\ are\\ Unix\\ shell\\ style:\\\n\\\n\\ \\ \\ \\ .*\\ \\ \\ \\ \\ \\ \\ matches\\ everything\\\n\\ \\ \\ \\ .\\ \\ \\ \\ \\ \\ \\ matches\\ any\\ single\\ character\\\n\\ \\ \\ \\ [seq]\\ \\ \\ matches\\ any\\ character\\ in\\ seq\\\n\\ \\ \\ \\ [^seq]\\ \\ matches\\ any\\ char\\ not\\ in\\ seq\\\n\\\n\\ \\ \\ \\ An\\ initial\\ period\\ in\\ FILENAME\\ is\\ not\\ special\\.\\\n\\ \\ \\ \\ Both\\ FILENAME\\ and\\ PATTERN\\ are\\ first\\ case\\-normalized\\\n\\ \\ \\ \\ if\\ the\\ operating\\ system\\ requires\\ it\\.\\\n\\ \\ \\ \\ If\\ you\\ don't\\ want\\ this,\\ use\\ fnmatchcase\\(FILENAME,\\ PATTERN\\)\\.\\\n\\ \\ \\ \\ Oc)\\Z"
    )


@pytest.mark.xfail(strict=True)
def test_7():
    var_20 = subject_fnmatch_.translate(
        pat="zOTest whether FILENAME matches PATTERN.\n\n    Patterns are Unix shell style:\n\n    *       matches everything\n    ?       matches any single character\n    [seq]   matches any character in seq\n    [!seq]  matches any char not in seq\n\n    An initial period in FILENAME is not special.\n    Both FILENAME and PATTERN are first case-normalized\n    if the operating system requires it.\n    If you don't want this, use fnmatchcase(FILENAME, PATTERN).\n    Oc"
    )
    assert (
        var_20
        == "(?s:zOTest\\ whether\\ FILENAME\\ matches\\ PATTERN\\.\\\n\\\n\\ \\ \\ \\ Patterns\\ are\\ Unix\\ shell\\ style:\\\n\\\n\\ \\ \\ \\ .*\\ \\ \\ \\ \\ \\ \\ matches\\ everything\\\n\\ \\ \\ \\ .\\ \\ \\ \\ \\ \\ \\ matches\\ any\\ single\\ character\\\n\\ \\ \\ \\ [seq]\\ \\ \\ matches\\ any\\ character\\ in\\ seq\\\n\\ \\ \\ \\ [^seq]\\ \\ matches\\ any\\ char\\ not\\ in\\ seq\\\n\\\n\\ \\ \\ \\ An\\ initial\\ period\\ in\\ FILENAME\\ is\\ not\\ special\\.\\\n\\ \\ \\ \\ Both\\ FILENAME\\ and\\ PATTERN\\ are\\ first\\ case\\-normalized\\\n\\ \\ \\ \\ if\\ the\\ operating\\ system\\ requires\\ it\\.\\\n\\ \\ \\ \\ If\\ you\\ don't\\ want\\ this,\\ use\\ fnmatchcase\\(FILENAME,\\ PATTERN\\)\\.\\\n\\ \\ \\ \\ Oc)\\Z"
    )
    subject_fnmatch_.fnmatchcase(name=-612.29, pat=var_20)


def test_8():
    var_20 = subject_fnmatch_.translate(pat="[ m")
    assert var_20 == "(?s:\\[\\ m)\\Z"


@pytest.mark.xfail(strict=True)
def test_9():
    subject_fnmatch_.filter(names=bool, pat='"i*')
