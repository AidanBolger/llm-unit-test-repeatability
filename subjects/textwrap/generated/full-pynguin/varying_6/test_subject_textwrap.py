#  This file was automatically generated using Pynguin.

import pytest
import sys
import subject_textwrap

subject_textwrap_ = sys.modules["subject_textwrap"]
import re


def test_0():
    subject_textwrap_.wrap(text="\\cJ:\tv?")


def test_1():
    var_14 = subject_textwrap_.indent(text="NX:+", prefix="")
    assert var_14 == "NX:+"
    var_16 = subject_textwrap_.dedent(
        text="\t\n\x0b\x0c\r ,Fill a single paragraph of text, returning a new string.\n\n    Reformat the single paragraph in 'text' to fit in lines of no more\n    than 'width' columns, and return a new string containing the entire\n    wrapped paragraph.  As with wrap(), tabs are expanded and other\n    whitespace characters converted to space.  See TextWrapper class for\n    available keyword args to customize wrapping behaviour.\n    ,  "
    )
    assert (
        var_16
        == "\n\x0b\x0c\r ,Fill a single paragraph of text, returning a new string.\n\n    Reformat the single paragraph in 'text' to fit in lines of no more\n    than 'width' columns, and return a new string containing the entire\n    wrapped paragraph.  As with wrap(), tabs are expanded and other\n    whitespace characters converted to space.  See TextWrapper class for\n    available keyword args to customize wrapping behaviour.\n    ,  "
    )
    var_17 = subject_textwrap_.TextWrapper(expand_tabs=[], drop_whitespace=var_14)
    assert var_17.width == 70
    assert var_17.initial_indent == ""
    assert var_17.subsequent_indent == ""
    assert var_17.replace_whitespace is True
    assert var_17.fix_sentence_endings is False
    assert var_17.break_long_words is True
    assert var_17.break_on_hyphens is True
    assert var_17.tabsize == 8
    assert var_17.placeholder == " [...]"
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
def test_2():
    subject_textwrap_.indent(
        text=[], prefix=b"\xb6~\x19\xb0dU\x1a\x00\xea\xc2\x16\xb6L\xb0", predicate=set()
    )


def test_3():
    var_0 = subject_textwrap_.TextWrapper(
        width=True,
        subsequent_indent=b"\x07\xb1\xa4\xde\xd2F\xdc\x05F\xd5\x01\xc5\xa5\xdd\xbfT\xc7A\x9d",
        replace_whitespace={"1{o)\\k`\\", True},
        tabsize="(?m)^",
    )
    assert var_0.initial_indent == ""
    assert var_0.expand_tabs is True
    assert var_0.fix_sentence_endings is False
    assert var_0.break_long_words is True
    assert var_0.drop_whitespace is True
    assert var_0.break_on_hyphens is True
    assert var_0.placeholder == " [...]"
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


def test_4():
    var_10 = subject_textwrap_.dedent(text="Cfy$")
    assert var_10 == "Cfy$"
    var_24 = subject_textwrap_.shorten(text=var_10, width=15)
    assert var_24 == "Cfy$"


@pytest.mark.xfail(strict=True)
def test_5():
    var_0 = subject_textwrap_.TextWrapper(
        width=True,
        subsequent_indent=b"\x07\xb1\xa4\xde\xd2F\xdc\x05F\xd5\x01\xc5\xa5\xdd\xbfT\xc7A\x9d",
        replace_whitespace={"1{o)\\k`\\", True},
        tabsize="(?m)^",
    )
    assert var_0.initial_indent == ""
    assert var_0.expand_tabs is True
    assert var_0.fix_sentence_endings is False
    assert var_0.break_long_words is True
    assert var_0.drop_whitespace is True
    assert var_0.break_on_hyphens is True
    assert var_0.placeholder == " [...]"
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
    subject_textwrap_.fill(text=var_0)


def test_6():
    var_10 = subject_textwrap_.dedent(text="[\\w!\"\\'&.,?]")
    assert var_10 == "[\\w!\"\\'&.,?]"
    var_24 = subject_textwrap_.shorten(text=var_10, width=15)
    assert var_24 == "[\\w!\"\\'&.,?]"


def test_7():
    var_10 = subject_textwrap_.dedent(text="")
    assert var_10 == ""


def test_8():
    var_10 = subject_textwrap_.dedent(text="[\\w!\"\\'&.,?]")
    assert var_10 == "[\\w!\"\\'&.,?]"
    var_16 = repr
    var_19 = subject_textwrap_.TextWrapper(
        expand_tabs=False,
        replace_whitespace=var_10,
        drop_whitespace=var_16,
        break_on_hyphens=var_16,
        placeholder=var_16,
    )
    assert var_19.width == 70
    assert var_19.initial_indent == ""
    assert var_19.subsequent_indent == ""
    assert var_19.fix_sentence_endings is False
    assert var_19.break_long_words is True
    assert var_19.tabsize == 8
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
    var_19.wrap(
        text="line-_wrap_chunks(chunks : [string]) -> [string]\n\n        Wrap a sequence of text chunks and return a list of lines of\n        length 'self.width' or less.  (If 'break_long_words' is false,\n        some lines may be longer than this.)  Chunks correspond roughly\n        to words and the whitespace between them: each chunk is\n        indivisible (modulo 'break_long_words'), but a line break can\n        come between any two chunks.  Chunks should not have internal\n        whitespace; ie. a chunk is either all whitespace or a \"word\".\n        Whitespace chunks will be removed from the beginning and end of\n        lines, but apart from that whitespace is preserved.\n        -Truncate"
    )


def test_9():
    subject_textwrap_.wrap(text="N_8p>C[YoDuDe6)", width=3)


def test_10():
    var_10 = subject_textwrap_.dedent(text="[\\w!\"\\'&.,?]")
    assert var_10 == "[\\w!\"\\'&.,?]"


@pytest.mark.xfail(strict=True)
def test_11():
    var_15 = subject_textwrap_.TextWrapper(
        fix_sentence_endings=b"5r\xc6y\x86\xd3\x0c\xd3\x97",
        max_lines="MG\x0bby8c@E8s<!CO_b9",
    )
    assert var_15.width == 70
    assert var_15.initial_indent == ""
    assert var_15.subsequent_indent == ""
    assert var_15.expand_tabs is True
    assert var_15.replace_whitespace is True
    assert var_15.break_long_words is True
    assert var_15.drop_whitespace is True
    assert var_15.break_on_hyphens is True
    assert var_15.tabsize == 8
    assert var_15.placeholder == " [...]"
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
    var_15.wrap(
        text="line-_wrap_chunks(chunks : [string]) -> [string]\n\n        Wrap a sequence of text chunks and return a list of lines of\n        length 'self.width' or less.  (If 'break_long_words' is false,\n        some lines may be longer than this.)  Chunks correspond roughly\n        to words and the whitespace between them: each chunk is\n        indivisible (modulo 'break_long_words'), but a line break can\n        come between any two chunks.  Chunks should not have internal\n        whitespace; ie. a chunk is either all whitespace or a \"word\".\n        Whitespace chunks will be removed from the beginning and end of\n        lines, but apart from that whitespace is preserved.\n        -Truncate"
    )


def test_12():
    subject_textwrap_.wrap(
        text="\t\n\x0b\x0c\r -Wrap a single paragraph of text, returning a list of wrapped lines.\n\n    Reformat the single paragraph in 'text' so it fits in lines of no\n    more than 'width' columns, and return a list of wrapped lines.  By\n    default, tabs in 'text' are expanded with string.expandtabs(), and\n    all other whitespace characters (including newline) are converted to\n    space.  See TextWrapper class for available keyword args to customize\n    wrapping behaviour.\n    -should-TextWrapper"
    )


@pytest.mark.xfail(strict=True)
def test_13():
    subject_textwrap_.wrap(text="")
    subject_textwrap_.indent(
        text=subject_textwrap_.wrap, prefix=("sm\x0c30dq[\tVh\n=>rc", -152)
    )


@pytest.mark.xfail(strict=True)
def test_14():
    var_15 = subject_textwrap_.TextWrapper(
        width=-5191.01,
        subsequent_indent=-1398,
        drop_whitespace={
            "\n        ( # any whitespace\n          %(ws)s+\n        | # em-dash between words\n          (?<=%(wp)s) -{2,} (?=\\w)\n        | # word, possibly hyphenated\n          %(nws)s+? (?:\n            # hyphenated word\n              -(?: (?<=%(lt)s{2}-) | (?<=%(lt)s-%(lt)s-))\n              (?= %(lt)s -? %(lt)s)\n            | # end of word\n              (?=%(ws)s|\\Z)\n            | # em-dash\n              (?<=%(wp)s) (?=-{2,}\\w)\n            )\n        )": -2592.62,
            "(?m)^": False,
        },
    )
    assert var_15.initial_indent == ""
    assert var_15.expand_tabs is True
    assert var_15.replace_whitespace is True
    assert var_15.fix_sentence_endings is False
    assert var_15.break_long_words is True
    assert var_15.break_on_hyphens is True
    assert var_15.tabsize == 8
    assert var_15.placeholder == " [...]"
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
    var_15.wrap(
        text="line-_wrap_chunks(chunks : [string]) -> [string]\n\n        Wrap a sequence of text chunks and return a list of lines of\n        length 'self.width' or less.  (If 'break_long_words' is false,\n        some lines may be longer than this.)  Chunks correspond roughly\n        to words and the whitespace between them: each chunk is\n        indivisible (modulo 'break_long_words'), but a line break can\n        come between any two chunks.  Chunks should not have internal\n        whitespace; ie. a chunk is either all whitespace or a \"word\".\n        Whitespace chunks will be removed from the beginning and end of\n        lines, but apart from that whitespace is preserved.\n        -Truncate"
    )


def test_15():
    var_0 = subject_textwrap_.TextWrapper(
        replace_whitespace=False, fix_sentence_endings={150}
    )
    assert var_0.width == 70
    assert var_0.subsequent_indent == ""
    assert var_0.expand_tabs is True
    assert var_0.break_long_words is True
    assert var_0.drop_whitespace is True
    assert var_0.break_on_hyphens is True
    assert var_0.tabsize == 8
    assert var_0.placeholder == " [...]"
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
    var_5 = var_0.fill(text="Chunks")
    assert var_5 == "Chunks"
    var_0.wrap(
        text="line-_wrap_chunks(chunks : [string]) -> [string]\n\n        Wrap a sequence of text chunks and return a list of lines of\n        length 'self.width' or less.  (If 'break_long_words' is false,\n        some lines may be longer than this.)  Chunks correspond roughly\n        to words and the whitespace between them: each chunk is\n        indivisible (modulo 'break_long_words'), but a line break can\n        come between any two chunks.  Chunks should not have internal\n        whitespace; ie. a chunk is either all whitespace or a \"word\".\n        Whitespace chunks will be removed from the beginning and end of\n        lines, but apart from that whitespace is preserved.\n        -Truncate"
    )
