#  This file was automatically generated using Pynguin.

import pytest
import sys
import subject_textwrap

subject_textwrap_ = sys.modules["subject_textwrap"]
import re


def test_0():
    subject_textwrap_.wrap(text="Text wrapping and filling.\n")


@pytest.mark.xfail(strict=True)
def test_1():
    subject_textwrap_.indent(text=b"t9", prefix=3040, predicate=5445)


def test_2():
    var_9 = subject_textwrap_.TextWrapper(
        subsequent_indent=lambda *args, **kwargs: True,
        replace_whitespace=str,
        break_long_words=repr,
    )
    assert var_9.width == 70
    assert var_9.initial_indent == ""
    assert var_9.expand_tabs is True
    assert var_9.fix_sentence_endings is False
    assert var_9.drop_whitespace is True
    assert var_9.break_on_hyphens is True
    assert var_9.tabsize == 8
    assert var_9.placeholder == " [...]"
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


def test_3():
    var_59 = subject_textwrap_.fill(text="!w[CJ>$Lxw9y%2")
    assert var_59 == "!w[CJ>$Lxw9y%2"


def test_4():
    var_58 = subject_textwrap_.indent(text="", prefix=False)
    assert var_58 == ""


def test_5():
    var_2 = subject_textwrap_.dedent(text="shorten")
    assert var_2 == "shorten"


@pytest.mark.xfail(strict=True)
def test_6():
    var_19 = subject_textwrap_.fill(text="", width=1)
    assert var_19 == ""
    subject_textwrap_.shorten(text=var_19, width=-876.66)


@pytest.mark.xfail(strict=True)
def test_7():
    var_54 = subject_textwrap_.TextWrapper(
        expand_tabs=False, replace_whitespace={}, tabsize=-2422, max_lines=False
    )
    assert var_54.width == 70
    assert var_54.initial_indent == ""
    assert var_54.subsequent_indent == ""
    assert var_54.fix_sentence_endings is False
    assert var_54.break_long_words is True
    assert var_54.drop_whitespace is True
    assert var_54.break_on_hyphens is True
    assert var_54.placeholder == " [...]"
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
    var_54.wrap(text=2201)


@pytest.mark.xfail(strict=True)
def test_8():
    var_2 = subject_textwrap_.dedent(text="shorten")
    assert var_2 == "shorten"
    var_51 = repr
    var_52 = subject_textwrap_.TextWrapper(
        subsequent_indent=None,
        expand_tabs=var_2,
        replace_whitespace=var_2,
        fix_sentence_endings=var_2,
        break_long_words=var_51,
        max_lines=var_2,
    )
    assert var_52.width == 70
    assert var_52.initial_indent == ""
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
    var_52.wrap(text=var_2)


def test_9():
    var_19 = subject_textwrap_.fill(text="", width=1)
    assert var_19 == ""


@pytest.mark.xfail(strict=True)
def test_10():
    var_59 = subject_textwrap_.fill(text="!w[CJ>$Lxw9y%2")
    assert var_59 == "!w[CJ>$Lxw9y%2"
    var_62 = subject_textwrap_.indent
    subject_textwrap_.indent(text=var_59, prefix=var_62)


@pytest.mark.xfail(strict=True)
def test_11():
    var_2 = subject_textwrap_.dedent(text="shorten")
    assert var_2 == "shorten"
    var_51 = repr
    var_52 = subject_textwrap_.TextWrapper(
        width=None,
        subsequent_indent=False,
        expand_tabs=b"\xf1\x868<\xdc9C",
        replace_whitespace=var_51,
        break_long_words=var_2,
        break_on_hyphens=var_2,
    )
    assert var_52.initial_indent == ""
    assert var_52.fix_sentence_endings is False
    assert var_52.drop_whitespace is True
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
    var_52.wrap(text=var_2)


def test_12():
    var_17 = subject_textwrap_.fill(
        text='_fix_sentence_endings(chunks : [string])\n\n        Correct for sentence endings buried in \'chunks\'.  Eg. when the\n        original text contains "... foo.\\nBar ...", munge_whitespace()\n        and split() will convert that to [..., "foo.", " ", "Bar", ...]\n        which has one too few spaces; this method simply changes the one\n        space to two.\n        '
    )
    assert (
        var_17
        == '_fix_sentence_endings(chunks : [string])          Correct for sentence\nendings buried in \'chunks\'.  Eg. when the         original text\ncontains "... foo.\\nBar ...", munge_whitespace()         and split()\nwill convert that to [..., "foo.", " ", "Bar", ...]         which has\none too few spaces; this method simply changes the one         space\nto two.'
    )
