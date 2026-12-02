#  This file was automatically generated using Pynguin.

import pytest
import sys
import subject_textwrap

subject_textwrap_ = sys.modules["subject_textwrap"]
import re


@pytest.mark.xfail(strict=True)
def test_0():
    var_0 = subject_textwrap_.TextWrapper(
        subsequent_indent={-2995, "nws"},
        expand_tabs=[],
        tabsize=complex(-2760.968, 1035.659),
        placeholder=False,
    )
    assert var_0.width == 70
    assert var_0.initial_indent == ""
    assert var_0.replace_whitespace is True
    assert var_0.fix_sentence_endings is False
    assert var_0.break_long_words is True
    assert var_0.drop_whitespace is True
    assert var_0.break_on_hyphens is True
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
    var_0.fill(text=var_0)


def test_1():
    var_33 = subject_textwrap_.fill(text="m7)")
    assert var_33 == "m7)"


def test_2():
    var_0 = subject_textwrap_.dedent(
        text="Adds 'prefix' to the beginning of selected lines in 'text'.\n\n    If 'predicate' is provided, 'prefix' will only be added to the lines\n    where 'predicate(line)' is True. If 'predicate' is not provided,\n    it will default to adding 'prefix' to all non-empty lines that do not\n    consist solely of whitespace characters.\n    :\n        ( # any whitespace\n          %(ws)s+\n        | # em-dash between words\n          (?<=%(wp)s) -{2,} (?=\\w)\n        | # word, possibly hyphenated\n          %(nws)s+? (?:\n            # hyphenated word\n              -(?: (?<=%(lt)s{2}-) | (?<=%(lt)s-%(lt)s-))\n              (?= %(lt)s -? %(lt)s)\n            | # end of word\n              (?=%(ws)s|\\Z)\n            | # em-dash\n              (?<=%(wp)s) (?=-{2,}\\w)\n            )\n        )"
    )
    assert (
        var_0
        == "Adds 'prefix' to the beginning of selected lines in 'text'.\n\n    If 'predicate' is provided, 'prefix' will only be added to the lines\n    where 'predicate(line)' is True. If 'predicate' is not provided,\n    it will default to adding 'prefix' to all non-empty lines that do not\n    consist solely of whitespace characters.\n    :\n        ( # any whitespace\n          %(ws)s+\n        | # em-dash between words\n          (?<=%(wp)s) -{2,} (?=\\w)\n        | # word, possibly hyphenated\n          %(nws)s+? (?:\n            # hyphenated word\n              -(?: (?<=%(lt)s{2}-) | (?<=%(lt)s-%(lt)s-))\n              (?= %(lt)s -? %(lt)s)\n            | # end of word\n              (?=%(ws)s|\\Z)\n            | # em-dash\n              (?<=%(wp)s) (?=-{2,}\\w)\n            )\n        )"
    )


@pytest.mark.xfail(strict=True)
def test_3():
    var_0 = subject_textwrap_.dedent(
        text="Adds 'prefix' to the beginning of selected lines in 'text'.\n\n    If 'predicate' is provided, 'prefix' will only be added to the lines\n    where 'predicate(line)' is True. If 'predicate' is not provided,\n    it will default to adding 'prefix' to all non-empty lines that do not\n    consist solely of whitespace characters.\n    :\n        ( # any whitespace\n          %(ws)s+\n        | # em-dash between words\n          (?<=%(wp)s) -{2,} (?=\\w)\n        | # word, possibly hyphenated\n          %(nws)s+? (?:\n            # hyphenated word\n              -(?: (?<=%(lt)s{2}-) | (?<=%(lt)s-%(lt)s-))\n              (?= %(lt)s -? %(lt)s)\n            | # end of word\n              (?=%(ws)s|\\Z)\n            | # em-dash\n              (?<=%(wp)s) (?=-{2,}\\w)\n            )\n        )"
    )
    assert (
        var_0
        == "Adds 'prefix' to the beginning of selected lines in 'text'.\n\n    If 'predicate' is provided, 'prefix' will only be added to the lines\n    where 'predicate(line)' is True. If 'predicate' is not provided,\n    it will default to adding 'prefix' to all non-empty lines that do not\n    consist solely of whitespace characters.\n    :\n        ( # any whitespace\n          %(ws)s+\n        | # em-dash between words\n          (?<=%(wp)s) -{2,} (?=\\w)\n        | # word, possibly hyphenated\n          %(nws)s+? (?:\n            # hyphenated word\n              -(?: (?<=%(lt)s{2}-) | (?<=%(lt)s-%(lt)s-))\n              (?= %(lt)s -? %(lt)s)\n            | # end of word\n              (?=%(ws)s|\\Z)\n            | # em-dash\n              (?<=%(wp)s) (?=-{2,}\\w)\n            )\n        )"
    )
    var_34 = hash
    var_35 = subject_textwrap_.indent
    subject_textwrap_.indent(text=var_34, prefix=var_35)


@pytest.mark.xfail(strict=True)
def test_4():
    subject_textwrap_.indent(
        text='[a-z][\\.\\!\\?][\\"\\\']?\\Z_fix_sentence_endings(chunks : [string])\n\n        Correct for sentence endings buried in \'chunks\'.  Eg. when the\n        original text contains "... foo.\\nBar ...", munge_whitespace()\n        and split() will convert that to [..., "foo.", " ", "Bar", ...]\n        which has one too few spaces; this method simply changes the one\n        space to two.\n        ',
        prefix=[],
    )


def test_5():
    var_13 = subject_textwrap_.TextWrapper(
        replace_whitespace={"dedent": True},
        break_long_words=complex(-1484.55765, -487.47894),
        break_on_hyphens=None,
        max_lines=None,
    )
    assert var_13.width == 70
    assert var_13.initial_indent == ""
    assert var_13.subsequent_indent == ""
    assert var_13.expand_tabs is True
    assert var_13.fix_sentence_endings is False
    assert var_13.drop_whitespace is True
    assert var_13.tabsize == 8
    assert var_13.placeholder == " [...]"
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


@pytest.mark.xfail(strict=True)
def test_6():
    subject_textwrap_.shorten(text=(), width=False)


@pytest.mark.xfail(strict=True)
def test_7():
    subject_textwrap_.indent(
        text=complex(-1880.4084595, -1393.0), prefix=803, predicate=False
    )


@pytest.mark.xfail(strict=True)
def test_8():
    subject_textwrap_.wrap(text=b"\x82:\x1c\x99e\xfd\x88\xbck5", width=set())


def test_9():
    var_0 = subject_textwrap_.dedent(text="qC\n~zIt")
    assert var_0 == "qC\n~zIt"
    var_31 = subject_textwrap_.TextWrapper(
        subsequent_indent=[],
        fix_sentence_endings=lambda *args, **kwargs: ":Fill a single paragraph of text, returning a new string.\n\n    Reformat the single paragraph in 'text' to fit in lines of no more\n    than 'width' columns, and return a new string containing the entire\n    wrapped paragraph.  As with wrap(), tabs are expanded and other\n    whitespace characters converted to space.  See TextWrapper class for\n    available keyword args to customize wrapping behaviour.\n    :hyphenated",
        drop_whitespace=var_0,
        break_on_hyphens=var_0,
        placeholder=var_0,
    )
    assert var_31.width == 70
    assert var_31.initial_indent == ""
    assert var_31.expand_tabs is True
    assert var_31.replace_whitespace is True
    assert var_31.break_long_words is True
    assert var_31.tabsize == 8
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
    var_31.wrap(text=var_0)


@pytest.mark.xfail(strict=True)
def test_10():
    var_0 = subject_textwrap_.dedent(
        text="Adds 'prefix' to the beginning of selected lines in 'text'.\n\n    If 'predicate' is provided, 'prefix' will only be added to the lines\n    where 'predicate(line)' is True. If 'predicate' is not provided,\n    it will default to adding 'prefix' to all non-empty lines that do not\n    consist solely of whitespace characters.\n    :\n        ( # any whitespace\n          %(ws)s+\n        | # em-dash between words\n          (?<=%(wp)s) -{2,} (?=\\w)\n        | # word, possibly hyphenated\n          %(nws)s+? (?:\n            # hyphenated word\n              -(?: (?<=%(lt)s{2}-) | (?<=%(lt)s-%(lt)s-))\n              (?= %(lt)s -? %(lt)s)\n            | # end of word\n              (?=%(ws)s|\\Z)\n            | # em-dash\n              (?<=%(wp)s) (?=-{2,}\\w)\n            )\n        )"
    )
    assert (
        var_0
        == "Adds 'prefix' to the beginning of selected lines in 'text'.\n\n    If 'predicate' is provided, 'prefix' will only be added to the lines\n    where 'predicate(line)' is True. If 'predicate' is not provided,\n    it will default to adding 'prefix' to all non-empty lines that do not\n    consist solely of whitespace characters.\n    :\n        ( # any whitespace\n          %(ws)s+\n        | # em-dash between words\n          (?<=%(wp)s) -{2,} (?=\\w)\n        | # word, possibly hyphenated\n          %(nws)s+? (?:\n            # hyphenated word\n              -(?: (?<=%(lt)s{2}-) | (?<=%(lt)s-%(lt)s-))\n              (?= %(lt)s -? %(lt)s)\n            | # end of word\n              (?=%(ws)s|\\Z)\n            | # em-dash\n              (?<=%(wp)s) (?=-{2,}\\w)\n            )\n        )"
    )
    subject_textwrap_.shorten(text=var_0, width=-662)


@pytest.mark.xfail(strict=True)
def test_11():
    var_0 = subject_textwrap_.dedent(
        text="Adds 'prefix' to the beginning of selected lines in 'text'.\n\n    If 'predicate' is provided, 'prefix' will only be added to the lines\n    where 'predicate(line)' is True. If 'predicate' is not provided,\n    it will default to adding 'prefix' to all non-empty lines that do not\n    consist solely of whitespace characters.\n    :\n        ( # any whitespace\n          %(ws)s+\n        | # em-dash between words\n          (?<=%(wp)s) -{2,} (?=\\w)\n        | # word, possibly hyphenated\n          %(nws)s+? (?:\n            # hyphenated word\n              -(?: (?<=%(lt)s{2}-) | (?<=%(lt)s-%(lt)s-))\n              (?= %(lt)s -? %(lt)s)\n            | # end of word\n              (?=%(ws)s|\\Z)\n            | # em-dash\n              (?<=%(wp)s) (?=-{2,}\\w)\n            )\n        )"
    )
    assert (
        var_0
        == "Adds 'prefix' to the beginning of selected lines in 'text'.\n\n    If 'predicate' is provided, 'prefix' will only be added to the lines\n    where 'predicate(line)' is True. If 'predicate' is not provided,\n    it will default to adding 'prefix' to all non-empty lines that do not\n    consist solely of whitespace characters.\n    :\n        ( # any whitespace\n          %(ws)s+\n        | # em-dash between words\n          (?<=%(wp)s) -{2,} (?=\\w)\n        | # word, possibly hyphenated\n          %(nws)s+? (?:\n            # hyphenated word\n              -(?: (?<=%(lt)s{2}-) | (?<=%(lt)s-%(lt)s-))\n              (?= %(lt)s -? %(lt)s)\n            | # end of word\n              (?=%(ws)s|\\Z)\n            | # em-dash\n              (?<=%(wp)s) (?=-{2,}\\w)\n            )\n        )"
    )
    var_31 = subject_textwrap_.TextWrapper(
        subsequent_indent=[],
        fix_sentence_endings=lambda *args, **kwargs: ":Fill a single paragraph of text, returning a new string.\n\n    Reformat the single paragraph in 'text' to fit in lines of no more\n    than 'width' columns, and return a new string containing the entire\n    wrapped paragraph.  As with wrap(), tabs are expanded and other\n    whitespace characters converted to space.  See TextWrapper class for\n    available keyword args to customize wrapping behaviour.\n    :hyphenated",
        drop_whitespace=var_0,
        break_on_hyphens=var_0,
        placeholder=var_0,
    )
    assert var_31.width == 70
    assert var_31.initial_indent == ""
    assert var_31.expand_tabs is True
    assert var_31.replace_whitespace is True
    assert var_31.break_long_words is True
    assert var_31.tabsize == 8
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
    var_31.wrap(text=var_0)


@pytest.mark.xfail(strict=True)
def test_12():
    var_0 = subject_textwrap_.dedent(text="qC\n~zIt")
    assert var_0 == "qC\n~zIt"
    var_40 = subject_textwrap_.TextWrapper(
        drop_whitespace={}, break_on_hyphens=var_0, max_lines=(), placeholder=var_0
    )
    assert var_40.width == 70
    assert var_40.initial_indent == ""
    assert var_40.subsequent_indent == ""
    assert var_40.expand_tabs is True
    assert var_40.replace_whitespace is True
    assert var_40.fix_sentence_endings is False
    assert var_40.break_long_words is True
    assert var_40.tabsize == 8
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
    var_40.wrap(text="YZ+\n3Gx")


def test_13():
    var_33 = subject_textwrap_.fill(text="")
    assert var_33 == ""


def test_14():
    var_33 = subject_textwrap_.fill(text="[]E3l=/WI\\\x0c;<(", width=True)
    assert var_33 == "[\n]\nE\n3\nl\n=\n/\nW\nI\n\\\n;\n<\n("


def test_15():
    var_0 = subject_textwrap_.dedent(text="qC\n~zIt")
    assert var_0 == "qC\n~zIt"
    var_31 = subject_textwrap_.TextWrapper(
        subsequent_indent=[],
        fix_sentence_endings=lambda *args, **kwargs: ":Fill a single paragraph of text, returning a new string.\n\n    Reformat the single paragraph in 'text' to fit in lines of no more\n    than 'width' columns, and return a new string containing the entire\n    wrapped paragraph.  As with wrap(), tabs are expanded and other\n    whitespace characters converted to space.  See TextWrapper class for\n    available keyword args to customize wrapping behaviour.\n    :hyphenated",
        drop_whitespace=var_0,
        break_on_hyphens=var_0,
        placeholder=var_0,
    )
    assert var_31.width == 70
    assert var_31.initial_indent == ""
    assert var_31.expand_tabs is True
    assert var_31.replace_whitespace is True
    assert var_31.break_long_words is True
    assert var_31.tabsize == 8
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
    var_31.wrap(text="__main__(between(%(lt)s)")
