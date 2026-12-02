#  This file was automatically generated using Pynguin.

import pytest
import sys
import subject_fnmatch

subject_fnmatch_ = sys.modules["subject_fnmatch"]


def test_0():
    var_5 = subject_fnmatch_.translate(pat=())
    assert var_5 == "(?s:)\\Z"
    subject_fnmatch_.filter(names=var_5, pat="z\x0b[5Z'G;vtbtg\rD!;6")


def test_1():
    var_5 = subject_fnmatch_.translate(pat="? ?")
    assert var_5 == "(?s:.\\ .)\\Z"


def test_2():
    var_5 = subject_fnmatch_.translate(
        pat=".*U*Test whether FILENAME matches PATTERN.\n\n    Patterns are Unix shell style:\n\n    *       matches everything\n    ?       matches any single character\n    [seq]   matches any character in seq\n    [!seq]  matches any char not in seq\n\n    An initial period in FILENAME is not special.\n    Both FILENAME and PATTERN are first case-normalized\n    if the operating system requires it.\n    If you don't want this, use fnmatchcase(FILENAME, PATTERN).\n    *-"
    )
    assert (
        var_5
        == "(?s:\\.(?>.*?U)(?>.*?Test\\ whether\\ FILENAME\\ matches\\ PATTERN\\.\\\n\\\n\\ \\ \\ \\ Patterns\\ are\\ Unix\\ shell\\ style:\\\n\\\n\\ \\ \\ \\ )(?>.*?\\ \\ \\ \\ \\ \\ \\ matches\\ everything\\\n\\ \\ \\ \\ .\\ \\ \\ \\ \\ \\ \\ matches\\ any\\ single\\ character\\\n\\ \\ \\ \\ [seq]\\ \\ \\ matches\\ any\\ character\\ in\\ seq\\\n\\ \\ \\ \\ [^seq]\\ \\ matches\\ any\\ char\\ not\\ in\\ seq\\\n\\\n\\ \\ \\ \\ An\\ initial\\ period\\ in\\ FILENAME\\ is\\ not\\ special\\.\\\n\\ \\ \\ \\ Both\\ FILENAME\\ and\\ PATTERN\\ are\\ first\\ case\\-normalized\\\n\\ \\ \\ \\ if\\ the\\ operating\\ system\\ requires\\ it\\.\\\n\\ \\ \\ \\ If\\ you\\ don't\\ want\\ this,\\ use\\ fnmatchcase\\(FILENAME,\\ PATTERN\\)\\.\\\n\\ \\ \\ \\ ).*\\-)\\Z"
    )
    subject_fnmatch_.filter(names=var_5, pat=var_5)
    var_14 = subject_fnmatch_.fnmatch(name=var_5, pat=var_5)
    assert var_14 is False


@pytest.mark.xfail(strict=True)
def test_3():
    subject_fnmatch_.fnmatchcase(name={}, pat="]:v:m:(?s:")


def test_4():
    var_5 = subject_fnmatch_.translate(pat=set())
    assert var_5 == "(?s:)\\Z"


def test_5():
    var_0 = subject_fnmatch_.translate(pat="*,?")
    assert var_0 == "(?s:.*,.)\\Z"


def test_6():
    var_5 = subject_fnmatch_.translate(pat="^=MT=U9*zDc%r]Sb=")
    assert var_5 == "(?s:\\^=MT=U9.*zDc%r\\]Sb=)\\Z"


@pytest.mark.xfail(strict=True)
def test_7():
    var_0 = subject_fnmatch_.translate(pat="vScsq/Q-ZdWEqeN8Fn")
    assert var_0 == "(?s:vScsq/Q\\-ZdWEqeN8Fn)\\Z"
    var_10 = subject_fnmatch_.filter(names=[], pat=var_0)
    var_14 = subject_fnmatch_.translate(pat=var_0)
    assert var_14 == "(?s:\\(.s:vScsq/Q\\\\\\-ZdWEqeN8Fn\\)\\\\Z)\\Z"
    subject_fnmatch_.fnmatchcase(name=var_10, pat=b"oL")


def test_8():
    var_5 = subject_fnmatch_.translate(pat=())
    assert var_5 == "(?s:)\\Z"
    subject_fnmatch_.filter(names=var_5, pat=var_5)


def test_9():
    var_5 = subject_fnmatch_.translate(
        pat=".*U*Test whether FILENAME matches PATTERN.\n\n    Patterns are Unix shell style:\n\n    *       matches everything\n    ?       matches any single character\n    [seq]   matches any character in seq\n    [!seq]  matches any char not in seq\n\n    An initial period in FILENAME is not special.\n    Both FILENAME and PATTERN are first case-normalized\n    if the operating system requires it.\n    If you don't want this, use fnmatchcase(FILENAME, PATTERN).\n    *-"
    )
    assert (
        var_5
        == "(?s:\\.(?>.*?U)(?>.*?Test\\ whether\\ FILENAME\\ matches\\ PATTERN\\.\\\n\\\n\\ \\ \\ \\ Patterns\\ are\\ Unix\\ shell\\ style:\\\n\\\n\\ \\ \\ \\ )(?>.*?\\ \\ \\ \\ \\ \\ \\ matches\\ everything\\\n\\ \\ \\ \\ .\\ \\ \\ \\ \\ \\ \\ matches\\ any\\ single\\ character\\\n\\ \\ \\ \\ [seq]\\ \\ \\ matches\\ any\\ character\\ in\\ seq\\\n\\ \\ \\ \\ [^seq]\\ \\ matches\\ any\\ char\\ not\\ in\\ seq\\\n\\\n\\ \\ \\ \\ An\\ initial\\ period\\ in\\ FILENAME\\ is\\ not\\ special\\.\\\n\\ \\ \\ \\ Both\\ FILENAME\\ and\\ PATTERN\\ are\\ first\\ case\\-normalized\\\n\\ \\ \\ \\ if\\ the\\ operating\\ system\\ requires\\ it\\.\\\n\\ \\ \\ \\ If\\ you\\ don't\\ want\\ this,\\ use\\ fnmatchcase\\(FILENAME,\\ PATTERN\\)\\.\\\n\\ \\ \\ \\ ).*\\-)\\Z"
    )


def test_10():
    var_5 = subject_fnmatch_.translate(
        pat=".*U*Test whether FILENAME matches PATTERN.\n\n    Patterns are Unix shell style:\n\n    *       matches everything\n    ?       matches any single character\n    [seq]   matches any character in seq\n    [!seq]  matches any char not in seq\n\n    An initial period in FILENAME is not special.\n    Both FILENAME and PATTERN are first case-normalized\n    if the operating system requires it.\n    If you don't want this, use fnmatchcase(FILENAME, PATTERN).\n    *-"
    )
    assert (
        var_5
        == "(?s:\\.(?>.*?U)(?>.*?Test\\ whether\\ FILENAME\\ matches\\ PATTERN\\.\\\n\\\n\\ \\ \\ \\ Patterns\\ are\\ Unix\\ shell\\ style:\\\n\\\n\\ \\ \\ \\ )(?>.*?\\ \\ \\ \\ \\ \\ \\ matches\\ everything\\\n\\ \\ \\ \\ .\\ \\ \\ \\ \\ \\ \\ matches\\ any\\ single\\ character\\\n\\ \\ \\ \\ [seq]\\ \\ \\ matches\\ any\\ character\\ in\\ seq\\\n\\ \\ \\ \\ [^seq]\\ \\ matches\\ any\\ char\\ not\\ in\\ seq\\\n\\\n\\ \\ \\ \\ An\\ initial\\ period\\ in\\ FILENAME\\ is\\ not\\ special\\.\\\n\\ \\ \\ \\ Both\\ FILENAME\\ and\\ PATTERN\\ are\\ first\\ case\\-normalized\\\n\\ \\ \\ \\ if\\ the\\ operating\\ system\\ requires\\ it\\.\\\n\\ \\ \\ \\ If\\ you\\ don't\\ want\\ this,\\ use\\ fnmatchcase\\(FILENAME,\\ PATTERN\\)\\.\\\n\\ \\ \\ \\ ).*\\-)\\Z"
    )
    var_11 = subject_fnmatch_.translate(pat=var_5)
    assert (
        var_11
        == "(?s:\\(.s:\\\\\\.\\(.>\\.(?>.*?.U\\)\\(.>\\.)(?>.*?.Test\\\\\\ whether\\\\\\ FILENAME\\\\\\ matches\\\\\\ PATTERN\\\\\\.\\\\\\\n\\\\\\\n\\\\\\ \\\\\\ \\\\\\ \\\\\\ Patterns\\\\\\ are\\\\\\ Unix\\\\\\ shell\\\\\\ style:\\\\\\\n\\\\\\\n\\\\\\ \\\\\\ \\\\\\ \\\\\\ \\)\\(.>\\.)(?>.*?.\\\\\\ \\\\\\ \\\\\\ \\\\\\ \\\\\\ \\\\\\ \\\\\\ matches\\\\\\ everything\\\\\\\n\\\\\\ \\\\\\ \\\\\\ \\\\\\ \\.\\\\\\ \\\\\\ \\\\\\ \\\\\\ \\\\\\ \\\\\\ \\\\\\ matches\\\\\\ any\\\\\\ single\\\\\\ character\\\\\\\n\\\\\\ \\\\\\ \\\\\\ \\\\\\ [seq]\\\\\\ \\\\\\ \\\\\\ matches\\\\\\ any\\\\\\ character\\\\\\ in\\\\\\ seq\\\\\\\n\\\\\\ \\\\\\ \\\\\\ \\\\\\ [\\^seq]\\\\\\ \\\\\\ matches\\\\\\ any\\\\\\ char\\\\\\ not\\\\\\ in\\\\\\ seq\\\\\\\n\\\\\\\n\\\\\\ \\\\\\ \\\\\\ \\\\\\ An\\\\\\ initial\\\\\\ period\\\\\\ in\\\\\\ FILENAME\\\\\\ is\\\\\\ not\\\\\\ special\\\\\\.\\\\\\\n\\\\\\ \\\\\\ \\\\\\ \\\\\\ Both\\\\\\ FILENAME\\\\\\ and\\\\\\ PATTERN\\\\\\ are\\\\\\ first\\\\\\ case\\\\\\-normalized\\\\\\\n\\\\\\ \\\\\\ \\\\\\ \\\\\\ if\\\\\\ the\\\\\\ operating\\\\\\ system\\\\\\ requires\\\\\\ it\\\\\\.\\\\\\\n\\\\\\ \\\\\\ \\\\\\ \\\\\\ If\\\\\\ you\\\\\\ don't\\\\\\ want\\\\\\ this,\\\\\\ use\\\\\\ fnmatchcase\\\\\\(FILENAME,\\\\\\ PATTERN\\\\\\)\\\\\\.\\\\\\\n\\\\\\ \\\\\\ \\\\\\ \\\\\\ \\)\\.).*\\\\\\-\\)\\\\Z)\\Z"
    )


def test_11():
    var_5 = subject_fnmatch_.translate(pat=".*")
    assert var_5 == "(?s:\\..*)\\Z"
    var_11 = subject_fnmatch_.translate(pat="6fM!4V{KE")
    assert var_11 == "(?s:6fM!4V\\{KE)\\Z"
