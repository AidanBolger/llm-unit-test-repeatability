#  This file was automatically generated using Pynguin.

import pytest
import sys
import subject_textwrap

subject_textwrap_ = sys.modules["subject_textwrap"]
import re


@pytest.mark.xfail(strict=True)
def test_0():
    var_0 = lambda *args, **kwargs: -1448
    var_1 = subject_textwrap_.TextWrapper(
        width=complex(-1975.5, 667.455078),
        expand_tabs=None,
        break_long_words=[],
        drop_whitespace=False,
        break_on_hyphens=var_0,
        tabsize=(True, -4685.12),
        max_lines=var_0,
        placeholder=complex(-2089.2058317, 1847.9091),
    )
    assert var_1.initial_indent == ""
    assert var_1.subsequent_indent == ""
    assert var_1.replace_whitespace is True
    assert var_1.fix_sentence_endings is False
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


def test_1():
    subject_textwrap_.wrap(
        text="(%s+)- -Collapse and truncate the given text to fit in the given width.\n\n    The text first has its whitespace collapsed.  If it then fits in\n    the *width*, it is returned as is.  Otherwise, as many words\n    as possible are joined and then the placeholder is appended::\n\n        >>> textwrap.shorten(\"Hello  world!\", width=12)\n        'Hello world!'\n        >>> textwrap.shorten(\"Hello  world!\", width=11)\n        'Hello [...]'\n    -^[ \t]+$",
        width=True,
    )


@pytest.mark.xfail(strict=True)
def test_2():
    subject_textwrap_.indent(text=2, prefix=subject_textwrap_.shorten)


def test_3():
    var_31 = subject_textwrap_.shorten(text="dedent.ello.'", width=17)
    assert var_31 == "dedent.ello.'"


@pytest.mark.xfail(strict=True)
def test_4():
    subject_textwrap_.fill(text=(1557, "2GW#u-</BMt}a\\z}2"))


@pytest.mark.xfail(strict=True)
def test_5():
    subject_textwrap_.indent(
        text=[-1457.12, 0, 889.69],
        prefix={"i": -2681},
        predicate=b"\xa1^\x10\xa8m)\x89wr6\xa7\xfe\xf5z\xdcH\xfa\xc35",
    )


@pytest.mark.xfail(strict=True)
def test_6():
    subject_textwrap_.indent(
        text="1(z", prefix=subject_textwrap_.indent, predicate=-1578
    )


@pytest.mark.xfail(strict=True)
def test_7():
    subject_textwrap_.indent(
        text='_fix_sentence_endings(chunks : [string])\n\n        Correct for sentence endings buried in \'chunks\'.  Eg. when the\n        original text contains "... foo.\\nBar ...", munge_whitespace()\n        and split() will convert that to [..., "foo.", " ", "Bar", ...]\n        which has one too few spaces; this method simply changes the one\n        space to two.\n        \nello\n!\n_fix_sentence_endings(chunks : [string])\n\n        Correct for sentence endings buried in \'chunks\'.  Eg. when the\n        original text contains "... foo.\\nBar ...", munge_whitespace()\n        and split() will convert that to [..., "foo.", " ", "Bar", ...]\n        which has one too few spaces; this method simply changes the one\n        space to two.\n        ',
        prefix=complex(1565.3775, 2062.5),
    )


def test_8():
    var_26 = subject_textwrap_.dedent(text="line = %r, margin = %r")
    assert var_26 == "line = %r, margin = %r"


@pytest.mark.xfail(strict=True)
def test_9():
    subject_textwrap_.wrap(
        text="\n    Object for wrapping/filling text.  The public interface consists of\n    the wrap() and fill() methods; the other methods are just there for\n    subclasses to override in order to tweak the default behaviour.\n    If you want to completely replace the main wrapping algorithm,\n    you'll probably have to override _wrap_chunks().\n\n    Several instance attributes control various aspects of wrapping:\n      width (default: 70)\n        the maximum width of wrapped lines (unless break_long_words\n        is false)\n      initial_indent (default: \"\")\n        string that will be prepended to the first line of wrapped\n        output.  Counts towards the line's width.\n      subsequent_indent (default: \"\")\n        string that will be prepended to all lines save the first\n        of wrapped output; also counts towards each line's width.\n      expand_tabs (default: true)\n        Expand tabs in input text to spaces before further processing.\n        Each tab will become 0 .. 'tabsize' spaces, depending on its position\n        in its line.  If false, each tab is treated as a single character.\n      tabsize (default: 8)\n        Expand tabs in input text to 0 .. 'tabsize' spaces, unless\n        'expand_tabs' is false.\n      replace_whitespace (default: true)\n        Replace all whitespace characters in the input text by spaces\n        after tab expansion.  Note that if expand_tabs is false and\n        replace_whitespace is true, every tab will be converted to a\n        single space!\n      fix_sentence_endings (default: false)\n        Ensure that sentence-ending punctuation is always followed\n        by two spaces.  Off by default because the algorithm is\n        (unavoidably) imperfect.\n      break_long_words (default: true)\n        Break words longer than 'width'.  If false, those words will not\n        be broken, and some lines might be longer than 'width'.\n      break_on_hyphens (default: true)\n        Allow breaking hyphenated words. If true, wrapping will occur\n        preferably on whitespaces and right after hyphens part of\n        compound words.\n      drop_whitespace (default: true)\n        Drop leading and trailing whitespace from lines.\n      max_lines (default: None)\n        Truncate wrapped lines.\n      placeholder (default: ' [...]')\n        Append to the last line of truncated text.\n    ,_handle_long_word(chunks : [string],\n                             cur_line : [string],\n                             cur_len : int, width : int)\n\n        Handle a chunk of text (most likely a word, not whitespace) that\n        is too long to fit in any line.\n        ",
        width=False,
    )


def test_10():
    subject_textwrap_.wrap(text="Mj")


@pytest.mark.xfail(strict=True)
def test_11():
    var_31 = subject_textwrap_.shorten(text="[%s],TextWrapper", width=11)
    assert var_31 == "[...]"
    subject_textwrap_.dedent(text=complex(-1788.0, 3220.972563))


@pytest.mark.xfail(strict=True)
def test_12():
    var_0 = subject_textwrap_.wrap(
        text="(%s+)- -Collapse and truncate the given text to fit in the given width.\n\n    The text first has its whitespace collapsed.  If it then fits in\n    the *width*, it is returned as is.  Otherwise, as many words\n    as possible are joined and then the placeholder is appended::\n\n        >>> textwrap.shorten(\"Hello  world!\", width=12)\n        'Hello world!'\n        >>> textwrap.shorten(\"Hello  world!\", width=11)\n        'Hello [...]'\n    -^[ \t]+$",
        width=True,
    )
    var_23 = subject_textwrap_.TextWrapper(
        expand_tabs=var_0,
        replace_whitespace=var_0,
        placeholder={
            "_handle_long_word(chunks : [string],\n                             cur_line : [string],\n                             cur_len : int, width : int)\n\n        Handle a chunk of text (most likely a word, not whitespace) that\n        is too long to fit in any line.\n        ": -1793.82,
            "ws": 0,
        },
    )
    assert var_23.width == 70
    assert var_23.expand_tabs == [
        "(",
        "%",
        "s",
        "+",
        ")",
        "-",
        "-",
        "C",
        "o",
        "l",
        "l",
        "a",
        "p",
        "s",
        "e",
        "a",
        "n",
        "d",
        "t",
        "r",
        "u",
        "n",
        "c",
        "a",
        "t",
        "e",
        "t",
        "h",
        "e",
        "g",
        "i",
        "v",
        "e",
        "n",
        "t",
        "e",
        "x",
        "t",
        "t",
        "o",
        "f",
        "i",
        "t",
        "i",
        "n",
        "t",
        "h",
        "e",
        "g",
        "i",
        "v",
        "e",
        "n",
        "w",
        "i",
        "d",
        "t",
        "h",
        ".",
        "T",
        "h",
        "e",
        "t",
        "e",
        "x",
        "t",
        "f",
        "i",
        "r",
        "s",
        "t",
        "h",
        "a",
        "s",
        "i",
        "t",
        "s",
        "w",
        "h",
        "i",
        "t",
        "e",
        "s",
        "p",
        "a",
        "c",
        "e",
        "c",
        "o",
        "l",
        "l",
        "a",
        "p",
        "s",
        "e",
        "d",
        ".",
        "I",
        "f",
        "i",
        "t",
        "t",
        "h",
        "e",
        "n",
        "f",
        "i",
        "t",
        "s",
        "i",
        "n",
        "t",
        "h",
        "e",
        "*",
        "w",
        "i",
        "d",
        "t",
        "h",
        "*",
        ",",
        "i",
        "t",
        "i",
        "s",
        "r",
        "e",
        "t",
        "u",
        "r",
        "n",
        "e",
        "d",
        "a",
        "s",
        "i",
        "s",
        ".",
        "O",
        "t",
        "h",
        "e",
        "r",
        "w",
        "i",
        "s",
        "e",
        ",",
        "a",
        "s",
        "m",
        "a",
        "n",
        "y",
        "w",
        "o",
        "r",
        "d",
        "s",
        "a",
        "s",
        "p",
        "o",
        "s",
        "s",
        "i",
        "b",
        "l",
        "e",
        "a",
        "r",
        "e",
        "j",
        "o",
        "i",
        "n",
        "e",
        "d",
        "a",
        "n",
        "d",
        "t",
        "h",
        "e",
        "n",
        "t",
        "h",
        "e",
        "p",
        "l",
        "a",
        "c",
        "e",
        "h",
        "o",
        "l",
        "d",
        "e",
        "r",
        "i",
        "s",
        "a",
        "p",
        "p",
        "e",
        "n",
        "d",
        "e",
        "d",
        ":",
        ":",
        ">",
        ">",
        ">",
        "t",
        "e",
        "x",
        "t",
        "w",
        "r",
        "a",
        "p",
        ".",
        "s",
        "h",
        "o",
        "r",
        "t",
        "e",
        "n",
        "(",
        '"',
        "H",
        "e",
        "l",
        "l",
        "o",
        "w",
        "o",
        "r",
        "l",
        "d",
        "!",
        '"',
        ",",
        "w",
        "i",
        "d",
        "t",
        "h",
        "=",
        "1",
        "2",
        ")",
        "'",
        "H",
        "e",
        "l",
        "l",
        "o",
        "w",
        "o",
        "r",
        "l",
        "d",
        "!",
        "'",
        ">",
        ">",
        ">",
        "t",
        "e",
        "x",
        "t",
        "w",
        "r",
        "a",
        "p",
        ".",
        "s",
        "h",
        "o",
        "r",
        "t",
        "e",
        "n",
        "(",
        '"',
        "H",
        "e",
        "l",
        "l",
        "o",
        "w",
        "o",
        "r",
        "l",
        "d",
        "!",
        '"',
        ",",
        "w",
        "i",
        "d",
        "t",
        "h",
        "=",
        "1",
        "1",
        ")",
        "'",
        "H",
        "e",
        "l",
        "l",
        "o",
        "[",
        ".",
        ".",
        ".",
        "]",
        "'",
        "-",
        "^",
        "[",
        "]",
        "+",
        "$",
    ]
    assert var_23.fix_sentence_endings is False
    assert var_23.break_on_hyphens is True
    assert var_23.tabsize == 8
    assert subject_textwrap_.TextWrapper.sentence_end_re == re.compile(
        "[a-z][\\.\\!\\?][\\\"\\']?\\Z"
    )
    var_23.wrap(
        text='Remove any common leading whitespace from every line in `text`.\n\n    This can be used to make triple-quoted strings line up with the left\n    edge of the display, while still presenting them in the source code\n    in indented form.\n\n    Note that tabs and spaces are both treated as whitespace, but they\n    are not equal: the lines "  hello" and "\\thello" are\n    considered to have no common leading whitespace.\n\n    Entirely blank lines are normalized to a newline character.\n    .lt'
    )
    subject_textwrap_.dedent(text=[])
