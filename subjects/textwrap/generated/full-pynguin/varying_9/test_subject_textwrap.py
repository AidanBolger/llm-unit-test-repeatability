#  This file was automatically generated using Pynguin.

import pytest
import sys
import subject_textwrap

subject_textwrap_ = sys.modules["subject_textwrap"]
import re


def test_0():
    subject_textwrap_.wrap(text="")


def test_1():
    var_54 = subject_textwrap_.dedent(text="X,Xx#u;q(Fa?t")
    assert var_54 == "X,Xx#u;q(Fa?t"


@pytest.mark.xfail(strict=True)
def test_2():
    subject_textwrap_.indent(text={298.91}, prefix=True, predicate=None)


@pytest.mark.xfail(strict=True)
def test_3():
    subject_textwrap_.indent(
        text=b"\xae\x15\xd5\xf6\xf3-\xf5\xca\xc8uer\x8a\xe1q\xbd", prefix={}
    )


def test_4():
    var_52 = subject_textwrap_.TextWrapper(
        expand_tabs=[],
        replace_whitespace=complex(-396.8297, 904.43),
        break_long_words=True,
    )
    assert var_52.width == 70
    assert var_52.initial_indent == ""
    assert var_52.subsequent_indent == ""
    assert var_52.fix_sentence_endings is False
    assert var_52.drop_whitespace is True
    assert var_52.break_on_hyphens is True
    assert var_52.tabsize == 8
    assert var_52.placeholder == " [...]"
    assert subject_textwrap_.TextWrapper.unicode_whitespace_trans == {
        9: 32,
        10: 32,
        11: 32,
        12: 32,
        13: 32,
        32: 32,
    }
    assert subject_textwrap_.TextWrapper.sentence_end_re == re.compile(
        "[a-z][\\.\\!\\?][\\\"\\']?\\Z"
    )


def test_5():
    var_54 = subject_textwrap_.dedent(text="X,Xx#u;q(Fa?t")
    assert var_54 == "X,Xx#u;q(Fa?t"
    var_55 = subject_textwrap_.TextWrapper(
        fix_sentence_endings=var_54, break_on_hyphens=False
    )
    assert var_55.width == 70
    assert var_55.subsequent_indent == ""
    assert var_55.expand_tabs is True
    assert var_55.replace_whitespace is True
    assert var_55.break_long_words is True
    assert var_55.drop_whitespace is True
    assert var_55.tabsize == 8
    assert var_55.placeholder == " [...]"
    assert subject_textwrap_.TextWrapper.sentence_end_re == re.compile(
        "[a-z][\\.\\!\\?][\\\"\\']?\\Z"
    )
    var_56 = var_55.fill(text=var_54)
    assert var_56 == "X,Xx#u;q(Fa?t"


@pytest.mark.xfail(strict=True)
def test_6():
    subject_textwrap_.fill(text=(-769, "X,Xx#u;q(Fa?t", 672))


@pytest.mark.xfail(strict=True)
def test_7():
    var_62 = lambda *args, **kwargs: "{t:C\nxncO.+v"
    subject_textwrap_.indent(text="G+M\t", prefix=var_62, predicate=var_62)


@pytest.mark.xfail(strict=True)
def test_8():
    subject_textwrap_.shorten(text="z)8\n\tI`Estcf", width=(True,))


def test_9():
    var_54 = subject_textwrap_.dedent(text="X,Xx#u;q(Fa?t")
    assert var_54 == "X,Xx#u;q(Fa?t"
    var_55 = subject_textwrap_.TextWrapper(max_lines=-925.65)
    assert var_55.width == 70
    assert var_55.subsequent_indent == ""
    assert var_55.expand_tabs is True
    assert var_55.fix_sentence_endings is False
    assert var_55.break_long_words is True
    assert var_55.drop_whitespace is True
    assert var_55.break_on_hyphens is True
    assert var_55.tabsize == 8
    assert subject_textwrap_.TextWrapper.sentence_end_re == re.compile(
        "[a-z][\\.\\!\\?][\\\"\\']?\\Z"
    )
    var_57 = var_55.fill(
        text="X,Xx#u;q(Fa?t wrap(text : string) -> [string]\n\n        Reformat the single paragraph in 'text' so it fits in lines of\n        no more than 'self.width' columns, and return a list of wrapped\n        lines.  Tabs in 'text' are expanded with string.expandtabs(),\n        and all other whitespace characters (including newline) are\n        converted to space.\n          [...] lt"
    )
    assert (
        var_57
        == "X,Xx#u;q(Fa?t wrap(text : string) -> [string]          Reformat [...]"
    )


@pytest.mark.xfail(strict=True)
def test_10():
    var_52 = subject_textwrap_.TextWrapper(
        expand_tabs=[],
        replace_whitespace=complex(-396.8297, 904.43),
        break_long_words=True,
    )
    assert var_52.width == 70
    assert var_52.initial_indent == ""
    assert var_52.subsequent_indent == ""
    assert var_52.fix_sentence_endings is False
    assert var_52.drop_whitespace is True
    assert var_52.break_on_hyphens is True
    assert var_52.tabsize == 8
    assert var_52.placeholder == " [...]"
    assert subject_textwrap_.TextWrapper.unicode_whitespace_trans == {
        9: 32,
        10: 32,
        11: 32,
        12: 32,
        13: 32,
        32: 32,
    }
    assert subject_textwrap_.TextWrapper.sentence_end_re == re.compile(
        "[a-z][\\.\\!\\?][\\\"\\']?\\Z"
    )
    var_54 = tuple
    var_52.fill(text=var_54)


def test_11():
    var_54 = subject_textwrap_.dedent(text="X,Xx#u;q(Fa?t")
    assert var_54 == "X,Xx#u;q(Fa?t"
    var_55 = subject_textwrap_.TextWrapper(max_lines=-925.65)
    assert var_55.width == 70
    assert var_55.subsequent_indent == ""
    assert var_55.expand_tabs is True
    assert var_55.replace_whitespace is True
    assert var_55.fix_sentence_endings is False
    assert var_55.break_long_words is True
    assert var_55.drop_whitespace is True
    assert var_55.break_on_hyphens is True
    assert var_55.tabsize == 8
    assert var_55.placeholder == " [...]"
    assert subject_textwrap_.TextWrapper.sentence_end_re == re.compile(
        "[a-z][\\.\\!\\?][\\\"\\']?\\Z"
    )
    var_56 = var_55.fill(text=var_54)
    assert var_56 == "X,Xx#u;q(Fa?t"


def test_12():
    var_54 = subject_textwrap_.dedent(text="X,Xx#u;q(Fa?t")
    assert var_54 == "X,Xx#u;q(Fa?t"
    subject_textwrap_.wrap(text=var_54)


def test_13():
    var_57 = subject_textwrap_.fill
    var_58 = subject_textwrap_.TextWrapper(break_on_hyphens=var_57)
    assert var_58.expand_tabs is True
    assert var_58.fix_sentence_endings is False
    assert var_58.break_long_words is True
    assert var_58.tabsize == 8
    assert var_58.placeholder == " [...]"
    assert subject_textwrap_.TextWrapper.sentence_end_re == re.compile(
        "[a-z][\\.\\!\\?][\\\"\\']?\\Z"
    )
    var_59 = var_58.fill(
        text="X,Xx#u;q(Fa?t wrap(text : string) -> [string]\n\n        Reformat the single paragraph in 'text' so it fits in lines of\n        no more than 'self.width' columns, and return a list of wrapped\n        lines.  Tabs in 'text' are expanded with string.expandtabs(),\n        and all other whitespace characters (including newline) are\n        converted to space.\n          [...] lt"
    )
    assert (
        var_59
        == "X,Xx#u;q(Fa?t wrap(text : string) -> [string]          Reformat the\nsingle paragraph in 'text' so it fits in lines of         no more than\n'self.width' columns, and return a list of wrapped         lines.\nTabs in 'text' are expanded with string.expandtabs(),         and all\nother whitespace characters (including newline) are         converted\nto space.           [...] lt"
    )


def test_14():
    var_54 = subject_textwrap_.dedent(text="hGWrhEYSK8KT'\x0c/i")
    assert var_54 == "hGWrhEYSK8KT'\x0c/i"
    subject_textwrap_.wrap(text=var_54)


def test_15():
    var_57 = "#Lg1Lqj4\nX4CWOlz"
    var_61 = subject_textwrap_.dedent(text=var_57)
    assert var_61 == "#Lg1Lqj4\nX4CWOlz"


@pytest.mark.xfail(strict=True)
def test_16():
    subject_textwrap_.wrap(text=",?L[?B,", width=-3352)


@pytest.mark.xfail(strict=True)
def test_17():
    var_0 = repr
    var_1 = subject_textwrap_.TextWrapper(
        expand_tabs=set(),
        replace_whitespace=None,
        fix_sentence_endings=var_0,
        break_long_words=False,
        drop_whitespace=var_0,
        max_lines=var_0,
    )
    assert var_1.width == 70
    assert var_1.initial_indent == ""
    assert var_1.subsequent_indent == ""
    assert var_1.break_on_hyphens is True
    assert var_1.tabsize == 8
    assert var_1.placeholder == " [...]"
    assert subject_textwrap_.TextWrapper.unicode_whitespace_trans == {
        9: 32,
        10: 32,
        11: 32,
        12: 32,
        13: 32,
        32: 32,
    }
    assert subject_textwrap_.TextWrapper.sentence_end_re == re.compile(
        "[a-z][\\.\\!\\?][\\\"\\']?\\Z"
    )
    var_1.fill(text=var_0)
