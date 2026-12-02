#  This file was automatically generated using Pynguin.

import pytest
import sys
import subject_textwrap

subject_textwrap_ = sys.modules["subject_textwrap"]
import re


def test_0():
    var_0 = subject_textwrap_.fill(
        text='_fix_sentence_endings(chunks : [string])\n\n        Correct for sentence endings buried in \'chunks\'.  Eg. when the\n        original text contains "... foo.\\nBar ...", munge_whitespace()\n        and split() will convert that to [..., "foo.", " ", "Bar", ...]\n        which has one too few spaces; this method simply changes the one\n        space to two.\n        .code._handle_long_word(chunks : [string],\n                             cur_line : [string],\n                             cur_len : int, width : int)\n\n        Handle a chunk of text (most likely a word, not whitespace) that\n        is too long to fit in any line.\n        .line = %r, margin = %r'
    )
    assert (
        var_0
        == '_fix_sentence_endings(chunks : [string])          Correct for sentence\nendings buried in \'chunks\'.  Eg. when the         original text\ncontains "... foo.\\nBar ...", munge_whitespace()         and split()\nwill convert that to [..., "foo.", " ", "Bar", ...]         which has\none too few spaces; this method simply changes the one         space\nto two.         .code._handle_long_word(chunks : [string],\ncur_line : [string],                              cur_len : int, width\n: int)          Handle a chunk of text (most likely a word, not\nwhitespace) that         is too long to fit in any line.         .line\n= %r, margin = %r'
    )


@pytest.mark.xfail(strict=True)
def test_1():
    subject_textwrap_.indent(text=6, prefix=set(), predicate=[True])


@pytest.mark.xfail(strict=True)
def test_2():
    subject_textwrap_.wrap(text=[])


@pytest.mark.xfail(strict=True)
def test_3():
    subject_textwrap_.shorten(text=tuple, width=(-517,))


def test_4():
    var_0 = subject_textwrap_.fill(
        text='_fix_sentence_endings(chunks : [string])\n\n        Correct for sentence endings buried in \'chunks\'.  Eg. when the\n        original text contains "... foo.\\nBar ...", munge_whitespace()\n        and split() will convert that to [..., "foo.", " ", "Bar", ...]\n        which has one too few spaces; this method simply changes the one\n        space to two.\n        .code._handle_long_word(chunks : [string],\n                             cur_line : [string],\n                             cur_len : int, width : int)\n\n        Handle a chunk of text (most likely a word, not whitespace) that\n        is too long to fit in any line.\n        .line = %r, margin = %r'
    )
    assert (
        var_0
        == '_fix_sentence_endings(chunks : [string])          Correct for sentence\nendings buried in \'chunks\'.  Eg. when the         original text\ncontains "... foo.\\nBar ...", munge_whitespace()         and split()\nwill convert that to [..., "foo.", " ", "Bar", ...]         which has\none too few spaces; this method simply changes the one         space\nto two.         .code._handle_long_word(chunks : [string],\ncur_line : [string],                              cur_len : int, width\n: int)          Handle a chunk of text (most likely a word, not\nwhitespace) that         is too long to fit in any line.         .line\n= %r, margin = %r'
    )
    var_4 = subject_textwrap_.indent(text=var_0, prefix=var_0)
    assert (
        var_4
        == '_fix_sentence_endings(chunks : [string])          Correct for sentence\nendings buried in \'chunks\'.  Eg. when the         original text\ncontains "... foo.\\nBar ...", munge_whitespace()         and split()\nwill convert that to [..., "foo.", " ", "Bar", ...]         which has\none too few spaces; this method simply changes the one         space\nto two.         .code._handle_long_word(chunks : [string],\ncur_line : [string],                              cur_len : int, width\n: int)          Handle a chunk of text (most likely a word, not\nwhitespace) that         is too long to fit in any line.         .line\n= %r, margin = %r_fix_sentence_endings(chunks : [string])          Correct for sentence\n_fix_sentence_endings(chunks : [string])          Correct for sentence\nendings buried in \'chunks\'.  Eg. when the         original text\ncontains "... foo.\\nBar ...", munge_whitespace()         and split()\nwill convert that to [..., "foo.", " ", "Bar", ...]         which has\none too few spaces; this method simply changes the one         space\nto two.         .code._handle_long_word(chunks : [string],\ncur_line : [string],                              cur_len : int, width\n: int)          Handle a chunk of text (most likely a word, not\nwhitespace) that         is too long to fit in any line.         .line\n= %r, margin = %rendings buried in \'chunks\'.  Eg. when the         original text\n_fix_sentence_endings(chunks : [string])          Correct for sentence\nendings buried in \'chunks\'.  Eg. when the         original text\ncontains "... foo.\\nBar ...", munge_whitespace()         and split()\nwill convert that to [..., "foo.", " ", "Bar", ...]         which has\none too few spaces; this method simply changes the one         space\nto two.         .code._handle_long_word(chunks : [string],\ncur_line : [string],                              cur_len : int, width\n: int)          Handle a chunk of text (most likely a word, not\nwhitespace) that         is too long to fit in any line.         .line\n= %r, margin = %rcontains "... foo.\\nBar ...", munge_whitespace()         and split()\n_fix_sentence_endings(chunks : [string])          Correct for sentence\nendings buried in \'chunks\'.  Eg. when the         original text\ncontains "... foo.\\nBar ...", munge_whitespace()         and split()\nwill convert that to [..., "foo.", " ", "Bar", ...]         which has\none too few spaces; this method simply changes the one         space\nto two.         .code._handle_long_word(chunks : [string],\ncur_line : [string],                              cur_len : int, width\n: int)          Handle a chunk of text (most likely a word, not\nwhitespace) that         is too long to fit in any line.         .line\n= %r, margin = %rwill convert that to [..., "foo.", " ", "Bar", ...]         which has\n_fix_sentence_endings(chunks : [string])          Correct for sentence\nendings buried in \'chunks\'.  Eg. when the         original text\ncontains "... foo.\\nBar ...", munge_whitespace()         and split()\nwill convert that to [..., "foo.", " ", "Bar", ...]         which has\none too few spaces; this method simply changes the one         space\nto two.         .code._handle_long_word(chunks : [string],\ncur_line : [string],                              cur_len : int, width\n: int)          Handle a chunk of text (most likely a word, not\nwhitespace) that         is too long to fit in any line.         .line\n= %r, margin = %rone too few spaces; this method simply changes the one         space\n_fix_sentence_endings(chunks : [string])          Correct for sentence\nendings buried in \'chunks\'.  Eg. when the         original text\ncontains "... foo.\\nBar ...", munge_whitespace()         and split()\nwill convert that to [..., "foo.", " ", "Bar", ...]         which has\none too few spaces; this method simply changes the one         space\nto two.         .code._handle_long_word(chunks : [string],\ncur_line : [string],                              cur_len : int, width\n: int)          Handle a chunk of text (most likely a word, not\nwhitespace) that         is too long to fit in any line.         .line\n= %r, margin = %rto two.         .code._handle_long_word(chunks : [string],\n_fix_sentence_endings(chunks : [string])          Correct for sentence\nendings buried in \'chunks\'.  Eg. when the         original text\ncontains "... foo.\\nBar ...", munge_whitespace()         and split()\nwill convert that to [..., "foo.", " ", "Bar", ...]         which has\none too few spaces; this method simply changes the one         space\nto two.         .code._handle_long_word(chunks : [string],\ncur_line : [string],                              cur_len : int, width\n: int)          Handle a chunk of text (most likely a word, not\nwhitespace) that         is too long to fit in any line.         .line\n= %r, margin = %rcur_line : [string],                              cur_len : int, width\n_fix_sentence_endings(chunks : [string])          Correct for sentence\nendings buried in \'chunks\'.  Eg. when the         original text\ncontains "... foo.\\nBar ...", munge_whitespace()         and split()\nwill convert that to [..., "foo.", " ", "Bar", ...]         which has\none too few spaces; this method simply changes the one         space\nto two.         .code._handle_long_word(chunks : [string],\ncur_line : [string],                              cur_len : int, width\n: int)          Handle a chunk of text (most likely a word, not\nwhitespace) that         is too long to fit in any line.         .line\n= %r, margin = %r: int)          Handle a chunk of text (most likely a word, not\n_fix_sentence_endings(chunks : [string])          Correct for sentence\nendings buried in \'chunks\'.  Eg. when the         original text\ncontains "... foo.\\nBar ...", munge_whitespace()         and split()\nwill convert that to [..., "foo.", " ", "Bar", ...]         which has\none too few spaces; this method simply changes the one         space\nto two.         .code._handle_long_word(chunks : [string],\ncur_line : [string],                              cur_len : int, width\n: int)          Handle a chunk of text (most likely a word, not\nwhitespace) that         is too long to fit in any line.         .line\n= %r, margin = %rwhitespace) that         is too long to fit in any line.         .line\n_fix_sentence_endings(chunks : [string])          Correct for sentence\nendings buried in \'chunks\'.  Eg. when the         original text\ncontains "... foo.\\nBar ...", munge_whitespace()         and split()\nwill convert that to [..., "foo.", " ", "Bar", ...]         which has\none too few spaces; this method simply changes the one         space\nto two.         .code._handle_long_word(chunks : [string],\ncur_line : [string],                              cur_len : int, width\n: int)          Handle a chunk of text (most likely a word, not\nwhitespace) that         is too long to fit in any line.         .line\n= %r, margin = %r= %r, margin = %r'
    )


@pytest.mark.xfail(strict=True)
def test_5():
    var_4 = subject_textwrap_.TextWrapper
    var_5 = subject_textwrap_.TextWrapper(
        width=-1081, break_long_words=var_4, drop_whitespace=var_4
    )
    assert var_5.initial_indent == ""
    assert var_5.subsequent_indent == ""
    assert var_5.expand_tabs is True
    assert var_5.replace_whitespace is True
    assert var_5.fix_sentence_endings is False
    assert var_5.break_on_hyphens is True
    assert var_5.tabsize == 8
    assert var_5.placeholder == " [...]"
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
    var_5.fill(
        text="TextWrapper\n\nfill(text : string) -> string\n\n        Reformat the single paragraph in 'text' to fit in lines of no\n        more than 'self.width' columns, and return a new string\n        containing the entire wrapped paragraph.\n        \nwidth"
    )


@pytest.mark.xfail(strict=True)
def test_6():
    var_8 = str
    var_9 = subject_textwrap_.TextWrapper(
        width=var_8, replace_whitespace={}, fix_sentence_endings=set(), placeholder=None
    )
    assert var_9.initial_indent == ""
    assert var_9.subsequent_indent == ""
    assert var_9.expand_tabs is True
    assert var_9.break_long_words is True
    assert var_9.drop_whitespace is True
    assert var_9.break_on_hyphens is True
    assert var_9.tabsize == 8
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
    var_9.wrap(text="na(mw\tTVFIX2W")


@pytest.mark.xfail(strict=True)
def test_7():
    var_0 = subject_textwrap_.fill(
        text="(%s+)-Remove any common leading whitespace from every line in `text`.\n\n    This can be used to make triple-quoted strings line up with the left\n    edge of the display, while still presenting them in the source code\n    in indented form.\n\n    Note that tabs and spaces are both treated as whitespace, but they\n    are not equal: the lines \"  hello\" and \"\\thello\" are\n    considered to have no common leading whitespace.\n\n    Entirely blank lines are normalized to a newline character.\n    -Text wrapping and filling.\n-fill(text : string) -> string\n\n        Reformat the single paragraph in 'text' to fit in lines of no\n        more than 'self.width' columns, and return a new string\n        containing the entire wrapped paragraph.\n        "
    )
    assert (
        var_0
        == "(%s+)-Remove any common leading whitespace from every line in `text`.\nThis can be used to make triple-quoted strings line up with the left\nedge of the display, while still presenting them in the source code\nin indented form.      Note that tabs and spaces are both treated as\nwhitespace, but they     are not equal: the lines \"  hello\" and\n\"\\thello\" are     considered to have no common leading whitespace.\nEntirely blank lines are normalized to a newline character.     -Text\nwrapping and filling. -fill(text : string) -> string          Reformat\nthe single paragraph in 'text' to fit in lines of no         more than\n'self.width' columns, and return a new string         containing the\nentire wrapped paragraph."
    )
    var_3 = []
    var_5 = subject_textwrap_.TextWrapper(
        expand_tabs="8^6e\x0b&Ev0U.ciI",
        replace_whitespace="Reformat-wrapped",
        drop_whitespace={"  ": var_3, "[%s]": -3286.71},
        break_on_hyphens="\\zf\r",
        max_lines=complex,
    )
    assert var_5.width == 70
    assert var_5.break_long_words is True
    assert var_5.tabsize == 8
    assert var_5.placeholder == " [...]"
    assert subject_textwrap_.TextWrapper.sentence_end_re == re.compile(
        "[a-z][\\.\\!\\?][\\\"\\']?\\Z"
    )
    var_5.wrap(text=var_0)


def test_8():
    var_0 = subject_textwrap_.fill(
        text="(%s+)-Remove any common leading whitespace from every line in `text`.\n\n    This can be used to make triple-quoted strings line up with the left\n    edge of the display, while still presenting them in the source code\n    in indented form.\n\n    Note that tabs and spaces are both treated as whitespace, but they\n    are not equal: the lines \"  hello\" and \"\\thello\" are\n    considered to have no common leading whitespace.\n\n    Entirely blank lines are normalized to a newline character.\n    -Text wrapping and filling.\n-fill(text : string) -> string\n\n        Reformat the single paragraph in 'text' to fit in lines of no\n        more than 'self.width' columns, and return a new string\n        containing the entire wrapped paragraph.\n        "
    )
    assert (
        var_0
        == "(%s+)-Remove any common leading whitespace from every line in `text`.\nThis can be used to make triple-quoted strings line up with the left\nedge of the display, while still presenting them in the source code\nin indented form.      Note that tabs and spaces are both treated as\nwhitespace, but they     are not equal: the lines \"  hello\" and\n\"\\thello\" are     considered to have no common leading whitespace.\nEntirely blank lines are normalized to a newline character.     -Text\nwrapping and filling. -fill(text : string) -> string          Reformat\nthe single paragraph in 'text' to fit in lines of no         more than\n'self.width' columns, and return a new string         containing the\nentire wrapped paragraph."
    )
    var_3 = [False]
    var_5 = subject_textwrap_.TextWrapper(
        width=1441.51,
        replace_whitespace=var_0,
        fix_sentence_endings=var_3,
        break_long_words={134.83, True},
    )
    assert var_5.expand_tabs is True
    assert var_5.break_on_hyphens is True
    assert var_5.tabsize == 8
    assert var_5.placeholder == " [...]"
    assert subject_textwrap_.TextWrapper.sentence_end_re == re.compile(
        "[a-z][\\.\\!\\?][\\\"\\']?\\Z"
    )
    var_5.wrap(text=var_0)


def test_9():
    var_0 = subject_textwrap_.fill(text="         :  :lt:whitespace,")
    assert var_0 == "         :  :lt:whitespace,"
    var_4 = subject_textwrap_.dedent(text=var_0)
    assert var_4 == ":  :lt:whitespace,"


def test_10():
    var_0 = subject_textwrap_.fill(text="u>b+lKK|g<PE KqC[d")
    assert var_0 == "u>b+lKK|g<PE KqC[d"
    var_4 = subject_textwrap_.dedent(text=var_0)
    assert var_4 == "u>b+lKK|g<PE KqC[d"


@pytest.mark.xfail(strict=True)
def test_11():
    subject_textwrap_.indent(text="o>*4Rtd&qahFh U\t", prefix=True, predicate=916.83)


def test_12():
    var_0 = subject_textwrap_.fill(
        text='_fix_sentence_endings(chunks : [string])\n\n        Correct for sentence endings buried in \'chunks\'.  Eg. when the\n        original text contains "... foo.\\nBar ...", munge_whitespace()\n        and split() will convert that to [..., "foo.", " ", "Bar", ...]\n        which has one too few spaces; this method simply changes the one\n        space to two.\n        .code._handle_long_word(chunks : [string],\n                             cur_line : [string],\n                             cur_len : int, width : int)\n\n        Handle a chunk of text (most likely a word, not whitespace) that\n        is too long to fit in any line.\n        .line = %r, margin = %r'
    )
    assert (
        var_0
        == '_fix_sentence_endings(chunks : [string])          Correct for sentence\nendings buried in \'chunks\'.  Eg. when the         original text\ncontains "... foo.\\nBar ...", munge_whitespace()         and split()\nwill convert that to [..., "foo.", " ", "Bar", ...]         which has\none too few spaces; this method simply changes the one         space\nto two.         .code._handle_long_word(chunks : [string],\ncur_line : [string],                              cur_len : int, width\n: int)          Handle a chunk of text (most likely a word, not\nwhitespace) that         is too long to fit in any line.         .line\n= %r, margin = %r'
    )
    var_4 = subject_textwrap_.dedent(text=var_0)
    assert (
        var_4
        == '_fix_sentence_endings(chunks : [string])          Correct for sentence\nendings buried in \'chunks\'.  Eg. when the         original text\ncontains "... foo.\\nBar ...", munge_whitespace()         and split()\nwill convert that to [..., "foo.", " ", "Bar", ...]         which has\none too few spaces; this method simply changes the one         space\nto two.         .code._handle_long_word(chunks : [string],\ncur_line : [string],                              cur_len : int, width\n: int)          Handle a chunk of text (most likely a word, not\nwhitespace) that         is too long to fit in any line.         .line\n= %r, margin = %r'
    )


def test_13():
    var_0 = subject_textwrap_.fill(text="         :  :lt:whitespace,")
    assert var_0 == "         :  :lt:whitespace,"


@pytest.mark.xfail(strict=True)
def test_14():
    var_6 = subject_textwrap_.fill
    var_7 = subject_textwrap_.TextWrapper(
        width=[],
        initial_indent=2815.61,
        subsequent_indent=[],
        expand_tabs={},
        break_long_words=-2053.64,
        max_lines=var_6,
        placeholder=var_6,
    )
    assert var_7.replace_whitespace is True
    assert var_7.fix_sentence_endings is False
    assert var_7.drop_whitespace is True
    assert var_7.break_on_hyphens is True
    assert var_7.tabsize == 8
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
    var_7.fill(text=104.56)


def test_15():
    var_0 = subject_textwrap_.fill(
        text="(%s+)-Remove any common leading whitespace from every line in `text`.\n\n    This can be used to make triple-quoted strings line up with the left\n    edge of the display, while still presenting them in the source code\n    in indented form.\n\n    Note that tabs and spaces are both treated as whitespace, but they\n    are not equal: the lines \"  hello\" and \"\\thello\" are\n    considered to have no common leading whitespace.\n\n    Entirely blank lines are normalized to a newline character.\n    -Text wrapping and filling.\n-fill(text : string) -> string\n\n        Reformat the single paragraph in 'text' to fit in lines of no\n        more than 'self.width' columns, and return a new string\n        containing the entire wrapped paragraph.\n        "
    )
    assert (
        var_0
        == "(%s+)-Remove any common leading whitespace from every line in `text`.\nThis can be used to make triple-quoted strings line up with the left\nedge of the display, while still presenting them in the source code\nin indented form.      Note that tabs and spaces are both treated as\nwhitespace, but they     are not equal: the lines \"  hello\" and\n\"\\thello\" are     considered to have no common leading whitespace.\nEntirely blank lines are normalized to a newline character.     -Text\nwrapping and filling. -fill(text : string) -> string          Reformat\nthe single paragraph in 'text' to fit in lines of no         more than\n'self.width' columns, and return a new string         containing the\nentire wrapped paragraph."
    )
    var_3 = []
    var_5 = subject_textwrap_.TextWrapper(
        expand_tabs=b"\x10", break_long_words=28, drop_whitespace=var_3, tabsize=False
    )
    assert var_5.width == 70
    assert var_5.break_on_hyphens is True
    assert var_5.placeholder == " [...]"
    assert subject_textwrap_.TextWrapper.sentence_end_re == re.compile(
        "[a-z][\\.\\!\\?][\\\"\\']?\\Z"
    )
    var_5.wrap(text=var_0)
    var_25 = subject_textwrap_.dedent
    var_26 = subject_textwrap_.TextWrapper(
        initial_indent=var_25,
        fix_sentence_endings=(),
        break_long_words="[^",
        break_on_hyphens=0,
    )
    assert var_26.expand_tabs is True
    assert var_26.tabsize == 8
