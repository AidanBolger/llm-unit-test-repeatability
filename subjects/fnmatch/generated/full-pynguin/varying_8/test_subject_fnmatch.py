#  This file was automatically generated using Pynguin.

import sys
import subject_fnmatch

subject_fnmatch_ = sys.modules["subject_fnmatch"]


def test_0():
    subject_fnmatch_.filter(names='))> \x0c"GO12J:T2`+VvG', pat='7oNz2"6{')


def test_1():
    subject_fnmatch_.filter(names=[], pat=b"\xc5\xe3H\x16d\xc8X\x9bi")


def test_2():
    var_15 = subject_fnmatch_.translate(
        pat="Test whether FILENAME matches PATTERN.\n\n    Patterns are Unix shell style:\n\n    *       matches everything\n    ?       matches any single character\n    [seq]   matches any character in seq\n    [!seq]  matches any char not in seq\n\n    An initial period in FILENAME is not special.\n    Both FILENAME and PATTERN are first case-normalized\n    if the operating system requires it.\n    If you don't want this, use fnmatchcase(FILENAME, PATTERN).\n    "
    )
    assert (
        var_15
        == "(?s:Test\\ whether\\ FILENAME\\ matches\\ PATTERN\\.\\\n\\\n\\ \\ \\ \\ Patterns\\ are\\ Unix\\ shell\\ style:\\\n\\\n\\ \\ \\ \\ .*\\ \\ \\ \\ \\ \\ \\ matches\\ everything\\\n\\ \\ \\ \\ .\\ \\ \\ \\ \\ \\ \\ matches\\ any\\ single\\ character\\\n\\ \\ \\ \\ [seq]\\ \\ \\ matches\\ any\\ character\\ in\\ seq\\\n\\ \\ \\ \\ [^seq]\\ \\ matches\\ any\\ char\\ not\\ in\\ seq\\\n\\\n\\ \\ \\ \\ An\\ initial\\ period\\ in\\ FILENAME\\ is\\ not\\ special\\.\\\n\\ \\ \\ \\ Both\\ FILENAME\\ and\\ PATTERN\\ are\\ first\\ case\\-normalized\\\n\\ \\ \\ \\ if\\ the\\ operating\\ system\\ requires\\ it\\.\\\n\\ \\ \\ \\ If\\ you\\ don't\\ want\\ this,\\ use\\ fnmatchcase\\(FILENAME,\\ PATTERN\\)\\.\\\n\\ \\ \\ \\ )\\Z"
    )
    var_38 = subject_fnmatch_.fnmatch(name=var_15, pat=var_15)
    assert var_38 is False


def test_3():
    var_15 = subject_fnmatch_.translate(pat={})
    assert var_15 == "(?s:)\\Z"


def test_4():
    var_15 = subject_fnmatch_.translate(
        pat="Test whether FILENAME matches PATTERN.\n\n    Patterns are Unix shell style:\n\n    *       matches everything\n    ?       matches any single character\n    [seq]   matches any character in seq\n    [!seq]  matches any char not in seq\n\n    An initial period in FILENAME is not special.\n    Both FILENAME and PATTERN are first case-normalized\n    if the operating system requires it.\n    If you don't want this, use fnmatchcase(FILENAME, PATTERN).\n    "
    )
    assert (
        var_15
        == "(?s:Test\\ whether\\ FILENAME\\ matches\\ PATTERN\\.\\\n\\\n\\ \\ \\ \\ Patterns\\ are\\ Unix\\ shell\\ style:\\\n\\\n\\ \\ \\ \\ .*\\ \\ \\ \\ \\ \\ \\ matches\\ everything\\\n\\ \\ \\ \\ .\\ \\ \\ \\ \\ \\ \\ matches\\ any\\ single\\ character\\\n\\ \\ \\ \\ [seq]\\ \\ \\ matches\\ any\\ character\\ in\\ seq\\\n\\ \\ \\ \\ [^seq]\\ \\ matches\\ any\\ char\\ not\\ in\\ seq\\\n\\\n\\ \\ \\ \\ An\\ initial\\ period\\ in\\ FILENAME\\ is\\ not\\ special\\.\\\n\\ \\ \\ \\ Both\\ FILENAME\\ and\\ PATTERN\\ are\\ first\\ case\\-normalized\\\n\\ \\ \\ \\ if\\ the\\ operating\\ system\\ requires\\ it\\.\\\n\\ \\ \\ \\ If\\ you\\ don't\\ want\\ this,\\ use\\ fnmatchcase\\(FILENAME,\\ PATTERN\\)\\.\\\n\\ \\ \\ \\ )\\Z"
    )


def test_5():
    subject_fnmatch_.filter(
        names="\x7f",
        pat="º\x02(\x02Translate a shell PATTERN to a regular expression.\n\n    There is no way to quote meta-characters.\n    \x02)",
    )


def test_6():
    var_15 = subject_fnmatch_.translate(pat="]a*af")
    assert var_15 == "(?s:\\]a.*af)\\Z"


def test_7():
    subject_fnmatch_.filter(names=[], pat=b"\xc5\xe3H\x16d\xc8X\x9bi")
    var_39 = subject_fnmatch_.translate(pat="[")
    assert var_39 == "(?s:\\[)\\Z"


def test_8():
    var_39 = subject_fnmatch_.translate(pat="[")
    assert var_39 == "(?s:\\[)\\Z"
    var_44 = subject_fnmatch_.fnmatchcase(name=var_39, pat=var_39)
    assert var_44 is True


def test_9():
    var_15 = subject_fnmatch_.translate(
        pat="Test whether FILENAME matches PATTERN.\n\n    Patterns are Unix shell style:\n\n    *       matches everything\n    ?       matches any single character\n    [seq]   matches any character in seq\n    [!seq]  matches any char not in seq\n\n    An initial period in FILENAME is not special.\n    Both FILENAME and PATTERN are first case-normalized\n    if the operating system requires it.\n    If you don't want this, use fnmatchcase(FILENAME, PATTERN).\n    "
    )
    assert (
        var_15
        == "(?s:Test\\ whether\\ FILENAME\\ matches\\ PATTERN\\.\\\n\\\n\\ \\ \\ \\ Patterns\\ are\\ Unix\\ shell\\ style:\\\n\\\n\\ \\ \\ \\ .*\\ \\ \\ \\ \\ \\ \\ matches\\ everything\\\n\\ \\ \\ \\ .\\ \\ \\ \\ \\ \\ \\ matches\\ any\\ single\\ character\\\n\\ \\ \\ \\ [seq]\\ \\ \\ matches\\ any\\ character\\ in\\ seq\\\n\\ \\ \\ \\ [^seq]\\ \\ matches\\ any\\ char\\ not\\ in\\ seq\\\n\\\n\\ \\ \\ \\ An\\ initial\\ period\\ in\\ FILENAME\\ is\\ not\\ special\\.\\\n\\ \\ \\ \\ Both\\ FILENAME\\ and\\ PATTERN\\ are\\ first\\ case\\-normalized\\\n\\ \\ \\ \\ if\\ the\\ operating\\ system\\ requires\\ it\\.\\\n\\ \\ \\ \\ If\\ you\\ don't\\ want\\ this,\\ use\\ fnmatchcase\\(FILENAME,\\ PATTERN\\)\\.\\\n\\ \\ \\ \\ )\\Z"
    )
    var_38 = subject_fnmatch_.translate(pat=var_15)
    assert (
        var_38
        == "(?s:\\(.s:Test\\\\\\ whether\\\\\\ FILENAME\\\\\\ matches\\\\\\ PATTERN\\\\\\.\\\\\\\n\\\\\\\n\\\\\\ \\\\\\ \\\\\\ \\\\\\ Patterns\\\\\\ are\\\\\\ Unix\\\\\\ shell\\\\\\ style:\\\\\\\n\\\\\\\n\\\\\\ \\\\\\ \\\\\\ \\\\\\ \\..*\\\\\\ \\\\\\ \\\\\\ \\\\\\ \\\\\\ \\\\\\ \\\\\\ matches\\\\\\ everything\\\\\\\n\\\\\\ \\\\\\ \\\\\\ \\\\\\ \\.\\\\\\ \\\\\\ \\\\\\ \\\\\\ \\\\\\ \\\\\\ \\\\\\ matches\\\\\\ any\\\\\\ single\\\\\\ character\\\\\\\n\\\\\\ \\\\\\ \\\\\\ \\\\\\ [seq]\\\\\\ \\\\\\ \\\\\\ matches\\\\\\ any\\\\\\ character\\\\\\ in\\\\\\ seq\\\\\\\n\\\\\\ \\\\\\ \\\\\\ \\\\\\ [\\^seq]\\\\\\ \\\\\\ matches\\\\\\ any\\\\\\ char\\\\\\ not\\\\\\ in\\\\\\ seq\\\\\\\n\\\\\\\n\\\\\\ \\\\\\ \\\\\\ \\\\\\ An\\\\\\ initial\\\\\\ period\\\\\\ in\\\\\\ FILENAME\\\\\\ is\\\\\\ not\\\\\\ special\\\\\\.\\\\\\\n\\\\\\ \\\\\\ \\\\\\ \\\\\\ Both\\\\\\ FILENAME\\\\\\ and\\\\\\ PATTERN\\\\\\ are\\\\\\ first\\\\\\ case\\\\\\-normalized\\\\\\\n\\\\\\ \\\\\\ \\\\\\ \\\\\\ if\\\\\\ the\\\\\\ operating\\\\\\ system\\\\\\ requires\\\\\\ it\\\\\\.\\\\\\\n\\\\\\ \\\\\\ \\\\\\ \\\\\\ If\\\\\\ you\\\\\\ don't\\\\\\ want\\\\\\ this,\\\\\\ use\\\\\\ fnmatchcase\\\\\\(FILENAME,\\\\\\ PATTERN\\\\\\)\\\\\\.\\\\\\\n\\\\\\ \\\\\\ \\\\\\ \\\\\\ \\)\\\\Z)\\Z"
    )
