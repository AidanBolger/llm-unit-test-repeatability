#  This file was automatically generated using Pynguin.

import pytest
import sys
import subject_textwrap

subject_textwrap_ = sys.modules["subject_textwrap"]
import re


def test_0():
    var_18 = subject_textwrap_.fill(
        text="_handle_long_word(chunks : [string],\n                             cur_line : [string],\n                             cur_len : int, width : int)\n\n        Handle a chunk of text (most likely a word, not whitespace) that\n        is too long to fit in any line.\n        "
    )
    assert (
        var_18
        == "_handle_long_word(chunks : [string],\ncur_line : [string],                              cur_len : int, width\n: int)          Handle a chunk of text (most likely a word, not\nwhitespace) that         is too long to fit in any line."
    )


def test_1():
    var_21 = subject_textwrap_.dedent(text="Tk/6;")
    assert var_21 == "Tk/6;"


@pytest.mark.xfail(strict=True)
def test_2():
    subject_textwrap_.indent(text=None, prefix={})


def test_3():
    var_11 = subject_textwrap_.TextWrapper(placeholder=[])
    assert var_11.width == 70
    assert var_11.initial_indent == ""
    assert var_11.subsequent_indent == ""
    assert var_11.expand_tabs is True
    assert var_11.replace_whitespace is True
    assert var_11.fix_sentence_endings is False
    assert var_11.break_long_words is True
    assert var_11.drop_whitespace is True
    assert var_11.break_on_hyphens is True
    assert var_11.tabsize == 8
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
    subject_textwrap_.wrap(text="%qb<")


@pytest.mark.xfail(strict=True)
def test_5():
    var_18 = subject_textwrap_.fill(
        text="_handle_long_word(chunks : [string],\n                             cur_line : [string],\n                             cur_len : int, width : int)\n\n        Handle a chunk of text (most likely a word, not whitespace) that\n        is too long to fit in any line.\n        "
    )
    assert (
        var_18
        == "_handle_long_word(chunks : [string],\ncur_line : [string],                              cur_len : int, width\n: int)          Handle a chunk of text (most likely a word, not\nwhitespace) that         is too long to fit in any line."
    )
    var_28 = subject_textwrap_.dedent(text=var_18)
    assert (
        var_28
        == "_handle_long_word(chunks : [string],\ncur_line : [string],                              cur_len : int, width\n: int)          Handle a chunk of text (most likely a word, not\nwhitespace) that         is too long to fit in any line."
    )
    subject_textwrap_.shorten(text=var_28, width=3)


@pytest.mark.xfail(strict=True)
def test_6():
    subject_textwrap_.indent(text=repr, prefix=94, predicate=911)


def test_7():
    var_18 = subject_textwrap_.fill(
        text="_handle_long_word(chunks : [string],\n                             cur_line : [string],\n                             cur_len : int, width : int)\n\n        Handle a chunk of text (most likely a word, not whitespace) that\n        is too long to fit in any line.\n        "
    )
    assert (
        var_18
        == "_handle_long_word(chunks : [string],\ncur_line : [string],                              cur_len : int, width\n: int)          Handle a chunk of text (most likely a word, not\nwhitespace) that         is too long to fit in any line."
    )
    var_28 = subject_textwrap_.dedent(text=var_18)
    assert (
        var_28
        == "_handle_long_word(chunks : [string],\ncur_line : [string],                              cur_len : int, width\n: int)          Handle a chunk of text (most likely a word, not\nwhitespace) that         is too long to fit in any line."
    )


@pytest.mark.xfail(strict=True)
def test_8():
    subject_textwrap_.indent(text=b"~{", prefix=lambda *args, **kwargs: True)


def test_9():
    var_32 = subject_textwrap_.TextWrapper(expand_tabs={}, drop_whitespace={"\r"})
    assert var_32.width == 70
    assert var_32.initial_indent == ""
    assert var_32.subsequent_indent == ""
    assert var_32.replace_whitespace is True
    assert var_32.fix_sentence_endings is False
    assert var_32.break_long_words is True
    assert var_32.break_on_hyphens is True
    assert var_32.tabsize == 8
    assert var_32.placeholder == " [...]"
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
    var_33 = var_32.fill(text="\t\n\x0b\x0c\r ")
    assert var_33 == ""


@pytest.mark.xfail(strict=True)
def test_10():
    var_36 = subject_textwrap_.TextWrapper(
        width={3194, True, False},
        subsequent_indent=0,
        replace_whitespace={},
        drop_whitespace=3,
        break_on_hyphens="B\x0ctQ\x0b\"'h.~Euc%f,Md\n",
        max_lines=b"kJ\x1c\xc0L\x06\xea\xcb\x8d\x07,\xb1X\x8e",
    )
    assert var_36.initial_indent == ""
    assert var_36.expand_tabs is True
    assert var_36.fix_sentence_endings is False
    assert var_36.break_long_words is True
    assert var_36.tabsize == 8
    assert var_36.placeholder == " [...]"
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
    var_36.wrap(text="n}A)MG}8_W\r!")


def test_11():
    var_18 = subject_textwrap_.fill(
        text="_handle_long_word(chunks : [string],\n                             cur_line : [string],\n                             cur_len : int, width : int)\n\n        Handle a chunk of text (most likely a word, not whitespace) that\n        is too long to fit in any line.\n        "
    )
    assert (
        var_18
        == "_handle_long_word(chunks : [string],\ncur_line : [string],                              cur_len : int, width\n: int)          Handle a chunk of text (most likely a word, not\nwhitespace) that         is too long to fit in any line."
    )
    var_28 = subject_textwrap_.fill(text=var_18, width=True)
    assert (
        var_28
        == "_\nh\na\nn\nd\nl\ne\n_\nl\no\nn\ng\n_\nw\no\nr\nd\n(\nc\nh\nu\nn\nk\ns\n:\n[\ns\nt\nr\ni\nn\ng\n]\n,\nc\nu\nr\n_\nl\ni\nn\ne\n:\n[\ns\nt\nr\ni\nn\ng\n]\n,\nc\nu\nr\n_\nl\ne\nn\n:\ni\nn\nt\n,\nw\ni\nd\nt\nh\n:\ni\nn\nt\n)\nH\na\nn\nd\nl\ne\na\nc\nh\nu\nn\nk\no\nf\nt\ne\nx\nt\n(\nm\no\ns\nt\nl\ni\nk\ne\nl\ny\na\nw\no\nr\nd\n,\nn\no\nt\nw\nh\ni\nt\ne\ns\np\na\nc\ne\n)\nt\nh\na\nt\ni\ns\nt\no\no\nl\no\nn\ng\nt\no\nf\ni\nt\ni\nn\na\nn\ny\nl\ni\nn\ne\n."
    )


@pytest.mark.xfail(strict=True)
def test_12():
    var_18 = subject_textwrap_.fill(
        text="_handle_long_word(chunks : [string],\n                             cur_line : [string],\n                             cur_len : int, width : int)\n\n        Handle a chunk of text (most likely a word, not whitespace) that\n        is too long to fit in any line.\n        "
    )
    assert (
        var_18
        == "_handle_long_word(chunks : [string],\ncur_line : [string],                              cur_len : int, width\n: int)          Handle a chunk of text (most likely a word, not\nwhitespace) that         is too long to fit in any line."
    )
    subject_textwrap_.shorten(text=var_18, width=-2528.1)


@pytest.mark.xfail(strict=True)
def test_13():
    var_18 = subject_textwrap_.fill(
        text="Wrap a single paragraph of text, returning a list of wrapped lines.\n\n    Reformat the single paragraph in 'text' so it fits in lines of no\n    more than 'width' columns, and return a list of wrapped lines.  By\n    default, tabs in 'text' are expanded with string.expandtabs(), and\n    all other whitespace characters (including newline) are converted to\n    space.  See TextWrapper class for available keyword args to customize\n    wrapping behaviour.\n    :space):_handle_long_word(chunks : [string],\n                             cur_line : [string],\n                             cur_len : int, width : int)\n\n        Handle a chunk of text (most likely a word, not whitespace) that\n        is too long to fit in any line.\n        :Collapse and truncate the given text to fit in the given width.\n\n    The text first has its whitespace collapsed.  If it then fits in\n    the *width*, it is returned as is.  Otherwise, as many words\n    as possible are joined and then the placeholder is appended::\n\n        >>> textwrap.shorten(\"Hello  world!\", width=12)\n        'Hello world!'\n        >>> textwrap.shorten(\"Hello  world!\", width=11)\n        'Hello [...]'\n    "
    )
    assert (
        var_18
        == "Wrap a single paragraph of text, returning a list of wrapped lines.\nReformat the single paragraph in 'text' so it fits in lines of no\nmore than 'width' columns, and return a list of wrapped lines.  By\ndefault, tabs in 'text' are expanded with string.expandtabs(), and\nall other whitespace characters (including newline) are converted to\nspace.  See TextWrapper class for available keyword args to customize\nwrapping behaviour.     :space):_handle_long_word(chunks : [string],\ncur_line : [string],                              cur_len : int, width\n: int)          Handle a chunk of text (most likely a word, not\nwhitespace) that         is too long to fit in any line.\n:Collapse and truncate the given text to fit in the given width.\nThe text first has its whitespace collapsed.  If it then fits in\nthe *width*, it is returned as is.  Otherwise, as many words     as\npossible are joined and then the placeholder is appended::\n>>> textwrap.shorten(\"Hello  world!\", width=12)         'Hello world!'\n>>> textwrap.shorten(\"Hello  world!\", width=11)         'Hello [...]'"
    )
    var_28 = subject_textwrap_.dedent(text=var_18)
    assert (
        var_28
        == "Wrap a single paragraph of text, returning a list of wrapped lines.\nReformat the single paragraph in 'text' so it fits in lines of no\nmore than 'width' columns, and return a list of wrapped lines.  By\ndefault, tabs in 'text' are expanded with string.expandtabs(), and\nall other whitespace characters (including newline) are converted to\nspace.  See TextWrapper class for available keyword args to customize\nwrapping behaviour.     :space):_handle_long_word(chunks : [string],\ncur_line : [string],                              cur_len : int, width\n: int)          Handle a chunk of text (most likely a word, not\nwhitespace) that         is too long to fit in any line.\n:Collapse and truncate the given text to fit in the given width.\nThe text first has its whitespace collapsed.  If it then fits in\nthe *width*, it is returned as is.  Otherwise, as many words     as\npossible are joined and then the placeholder is appended::\n>>> textwrap.shorten(\"Hello  world!\", width=12)         'Hello world!'\n>>> textwrap.shorten(\"Hello  world!\", width=11)         'Hello [...]'"
    )
    subject_textwrap_.shorten(text=(var_18, var_18, var_18), width=str)


@pytest.mark.xfail(strict=True)
def test_14():
    var_18 = subject_textwrap_.fill(
        text="_handle_long_word(chunks : [string],\n                             cur_line : [string],\n                             cur_len : int, width : int)\n\n        Handle a chunk of text (most likely a word, not whitespace) that\n        is too long to fit in any line.\n        "
    )
    assert (
        var_18
        == "_handle_long_word(chunks : [string],\ncur_line : [string],                              cur_len : int, width\n: int)          Handle a chunk of text (most likely a word, not\nwhitespace) that         is too long to fit in any line."
    )
    var_39 = subject_textwrap_.TextWrapper(
        width=abs,
        initial_indent=lambda *args, **kwargs: 4347,
        fix_sentence_endings=var_18,
        max_lines=var_18,
        placeholder=var_18,
    )
    assert var_39.expand_tabs is True
    assert var_39.break_long_words is True
    assert var_39.break_on_hyphens is True
    assert var_39.tabsize == 8
    assert subject_textwrap_.TextWrapper.sentence_end_re == re.compile(
        "[a-z][\\.\\!\\?][\\\"\\']?\\Z"
    )
    var_39.fill(text=var_18)


def test_15():
    var_29 = subject_textwrap_.TextWrapper(
        fix_sentence_endings=complex(-781.454, -4045.9917), placeholder={"^[ \t]+$": 2}
    )
    assert var_29.width == 70
    assert var_29.subsequent_indent == ""
    assert var_29.expand_tabs is True
    assert var_29.replace_whitespace is True
    assert var_29.break_long_words is True
    assert var_29.drop_whitespace is True
    assert var_29.break_on_hyphens is True
    assert var_29.tabsize == 8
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
    var_30 = var_29.fill(text="r")
    assert var_30 == "r"


@pytest.mark.xfail(strict=True)
def test_16():
    var_18 = subject_textwrap_.fill(
        text="_handle_long_word(chunks : [string],\n                             cur_line : [string],\n                             cur_len : int, width : int)\n\n        Handle a chunk of text (most likely a word, not whitespace) that\n        is too long to fit in any line.\n        "
    )
    assert (
        var_18
        == "_handle_long_word(chunks : [string],\ncur_line : [string],                              cur_len : int, width\n: int)          Handle a chunk of text (most likely a word, not\nwhitespace) that         is too long to fit in any line."
    )
    var_29 = subject_textwrap_.TextWrapper(
        expand_tabs=b'\x1e\x1f$&s\xa2\xaf\x05x\x01K\x9d\xab\x8a\xfc"',
        break_long_words=var_18,
        break_on_hyphens=-2528.1,
    )
    assert var_29.width == 70
    assert var_29.fix_sentence_endings is False
    assert var_29.tabsize == 8
    assert var_29.placeholder == " [...]"
    assert subject_textwrap_.TextWrapper.sentence_end_re == re.compile(
        "[a-z][\\.\\!\\?][\\\"\\']?\\Z"
    )
    var_29.wrap(text="")
    var_31 = subject_textwrap_.fill
    subject_textwrap_.fill(text=var_31)
