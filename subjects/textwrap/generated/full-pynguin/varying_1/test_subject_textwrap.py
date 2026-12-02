#  This file was automatically generated using Pynguin.

import pytest
import sys
import subject_textwrap

subject_textwrap_ = sys.modules["subject_textwrap"]
import re


def test_0():
    subject_textwrap_.wrap(text="f0NL+x\n|e\x0bN|")


def test_1():
    var_8 = subject_textwrap_.dedent(text="y9^|_nTLZ[5")
    assert var_8 == "y9^|_nTLZ[5"
    var_13 = subject_textwrap_.indent(text=var_8, prefix=var_8)
    assert var_13 == "y9^|_nTLZ[5y9^|_nTLZ[5"


def test_2():
    var_6 = subject_textwrap_.TextWrapper(drop_whitespace=1103.84)
    assert var_6.width == 70
    assert var_6.initial_indent == ""
    assert var_6.subsequent_indent == ""
    assert var_6.expand_tabs is True
    assert var_6.replace_whitespace is True
    assert var_6.fix_sentence_endings is False
    assert var_6.break_long_words is True
    assert var_6.break_on_hyphens is True
    assert var_6.tabsize == 8
    assert var_6.placeholder == " [...]"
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
    var_8 = subject_textwrap_.dedent(text="y9^|_nTLZ[5")
    assert var_8 == "y9^|_nTLZ[5"
    var_13 = subject_textwrap_.shorten(text=var_8, width=265.99)
    assert var_13 == "y9^|_nTLZ[5"


@pytest.mark.xfail(strict=True)
def test_4():
    subject_textwrap_.fill(text=True)


def test_5():
    var_35 = subject_textwrap_.dedent(text="MAT/~ifnq")
    assert var_35 == "MAT/~ifnq"


@pytest.mark.xfail(strict=True)
def test_6():
    subject_textwrap_.indent(text=(), prefix=False, predicate=[214.63, True, 397])


@pytest.mark.xfail(strict=True)
def test_7():
    var_40 = tuple
    var_41 = subject_textwrap_.TextWrapper(
        width=None,
        expand_tabs=[2, -131.8],
        fix_sentence_endings=var_40,
        drop_whitespace=var_40,
    )
    assert var_41.initial_indent == ""
    assert var_41.subsequent_indent == ""
    assert var_41.replace_whitespace is True
    assert var_41.break_long_words is True
    assert var_41.break_on_hyphens is True
    assert var_41.tabsize == 8
    assert var_41.placeholder == " [...]"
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
    var_41.fill(text="dedent")


def test_8():
    var_13 = subject_textwrap_.dedent(
        text='\n        ( # any whitespace\n          %(ws)s+\n        | # em-dash between words\n          (?<=%(wp)s) -{2,} (?=\\w)\n        | # word, possibly hyphenated\n          %(nws)s+? (?:\n            # hyphenated word\n              -(?: (?<=%(lt)s{2}-) | (?<=%(lt)s-%(lt)s-))\n              (?= %(lt)s -? %(lt)s)\n            | # end of word\n              (?=%(ws)s|\\Z)\n            | # em-dash\n              (?<=%(wp)s) (?=-{2,}\\w)\n            )\n        )\n_munge_whitespace(text : string) -> string\n\n        Munge whitespace in text: expand tabs and convert all other\n        whitespace characters to spaces.  Eg. " foo\\tbar\\n\\nbaz"\n        becomes " foo    bar  baz".\n        \n\t\n\x0b\x0c\r '
    )
    assert (
        var_13
        == '\n        ( # any whitespace\n          %(ws)s+\n        | # em-dash between words\n          (?<=%(wp)s) -{2,} (?=\\w)\n        | # word, possibly hyphenated\n          %(nws)s+? (?:\n            # hyphenated word\n              -(?: (?<=%(lt)s{2}-) | (?<=%(lt)s-%(lt)s-))\n              (?= %(lt)s -? %(lt)s)\n            | # end of word\n              (?=%(ws)s|\\Z)\n            | # em-dash\n              (?<=%(wp)s) (?=-{2,}\\w)\n            )\n        )\n_munge_whitespace(text : string) -> string\n\n        Munge whitespace in text: expand tabs and convert all other\n        whitespace characters to spaces.  Eg. " foo\\tbar\\n\\nbaz"\n        becomes " foo    bar  baz".\n\n\n\x0b\x0c\r '
    )


def test_9():
    subject_textwrap_.wrap(
        text="\n    Object for wrapping/filling text.  The public interface consists of\n    the wrap() and fill() methods; the other methods are just there for\n    subclasses to override in order to tweak the default behaviour.\n    If you want to completely replace the main wrapping algorithm,\n    you'll probably have to override _wrap_chunks().\n\n    Several instance attributes control various aspects of wrapping:\n      width (default: 70)\n        the maximum width of wrapped lines (unless break_long_words\n        is false)\n      initial_indent (default: \"\")\n        string that will be prepended to the first line of wrapped\n        output.  Counts towards the line's width.\n      subsequent_indent (default: \"\")\n        string that will be prepended to all lines save the first\n        of wrapped output; also counts towards each line's width.\n      expand_tabs (default: true)\n        Expand tabs in input text to spaces before further processing.\n        Each tab will become 0 .. 'tabsize' spaces, depending on its position\n        in its line.  If false, each tab is treated as a single character.\n      tabsize (default: 8)\n        Expand tabs in input text to 0 .. 'tabsize' spaces, unless\n        'expand_tabs' is false.\n      replace_whitespace (default: true)\n        Replace all whitespace characters in the input text by spaces\n        after tab expansion.  Note that if expand_tabs is false and\n        replace_whitespace is true, every tab will be converted to a\n        single space!\n      fix_sentence_endings (default: false)\n        Ensure that sentence-ending punctuation is always followed\n        by two spaces.  Off by default because the algorithm is\n        (unavoidably) imperfect.\n      break_long_words (default: true)\n        Break words longer than 'width'.  If false, those words will not\n        be broken, and some lines might be longer than 'width'.\n      break_on_hyphens (default: true)\n        Allow breaking hyphenated words. If true, wrapping will occur\n        preferably on whitespaces and right after hyphens part of\n        compound words.\n      drop_whitespace (default: true)\n        Drop leading and trailing whitespace from lines.\n      max_lines (default: None)\n        Truncate wrapped lines.\n      placeholder (default: ' [...]')\n        Append to the last line of truncated text.\n    "
    )


@pytest.mark.xfail(strict=True)
def test_10():
    var_15 = subject_textwrap_.TextWrapper(expand_tabs=set())
    assert var_15.width == 70
    assert var_15.initial_indent == ""
    assert var_15.subsequent_indent == ""
    assert var_15.replace_whitespace is True
    assert var_15.fix_sentence_endings is False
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
    var_15.fill(text=var_15)


@pytest.mark.xfail(strict=True)
def test_11():
    var_13 = subject_textwrap_.dedent(
        text='\n        ( # any whitespace\n          %(ws)s+\n        | # em-dash between words\n          (?<=%(wp)s) -{2,} (?=\\w)\n        | # word, possibly hyphenated\n          %(nws)s+? (?:\n            # hyphenated word\n              -(?: (?<=%(lt)s{2}-) | (?<=%(lt)s-%(lt)s-))\n              (?= %(lt)s -? %(lt)s)\n            | # end of word\n              (?=%(ws)s|\\Z)\n            | # em-dash\n              (?<=%(wp)s) (?=-{2,}\\w)\n            )\n        )\n_munge_whitespace(text : string) -> string\n\n        Munge whitespace in text: expand tabs and convert all other\n        whitespace characters to spaces.  Eg. " foo\\tbar\\n\\nbaz"\n        becomes " foo    bar  baz".\n        \n\t\n\x0b\x0c\r '
    )
    assert (
        var_13
        == '\n        ( # any whitespace\n          %(ws)s+\n        | # em-dash between words\n          (?<=%(wp)s) -{2,} (?=\\w)\n        | # word, possibly hyphenated\n          %(nws)s+? (?:\n            # hyphenated word\n              -(?: (?<=%(lt)s{2}-) | (?<=%(lt)s-%(lt)s-))\n              (?= %(lt)s -? %(lt)s)\n            | # end of word\n              (?=%(ws)s|\\Z)\n            | # em-dash\n              (?<=%(wp)s) (?=-{2,}\\w)\n            )\n        )\n_munge_whitespace(text : string) -> string\n\n        Munge whitespace in text: expand tabs and convert all other\n        whitespace characters to spaces.  Eg. " foo\\tbar\\n\\nbaz"\n        becomes " foo    bar  baz".\n\n\n\x0b\x0c\r '
    )
    var_26 = float
    subject_textwrap_.indent(text=var_13, prefix=var_26)


def test_12():
    var_40 = tuple
    var_41 = subject_textwrap_.TextWrapper(
        subsequent_indent=subject_textwrap_.fill, break_on_hyphens=var_40
    )
    assert var_41.width == 70
    assert var_41.expand_tabs is True
    assert var_41.replace_whitespace is True
    assert var_41.fix_sentence_endings is False
    assert var_41.break_long_words is True
    assert var_41.drop_whitespace is True
    assert var_41.tabsize == 8
    assert var_41.placeholder == " [...]"
    assert subject_textwrap_.TextWrapper.sentence_end_re == re.compile(
        "[a-z][\\.\\!\\?][\\\"\\']?\\Z"
    )
    var_42 = var_41.fill(text="dedent")
    assert var_42 == "dedent"


@pytest.mark.xfail(strict=True)
def test_13():
    var_40 = tuple
    var_41 = subject_textwrap_.TextWrapper(
        width=None,
        expand_tabs=[2, -131.8],
        fix_sentence_endings=var_40,
        drop_whitespace=var_40,
    )
    assert var_41.initial_indent == ""
    assert var_41.subsequent_indent == ""
    assert var_41.replace_whitespace is True
    assert var_41.break_long_words is True
    assert var_41.break_on_hyphens is True
    assert var_41.tabsize == 8
    assert var_41.placeholder == " [...]"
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
    var_41.wrap(text="X\x0bINz<z")


@pytest.mark.xfail(strict=True)
def test_14():
    var_13 = subject_textwrap_.dedent(
        text='\n        ( # any whitespace\n          %(ws)s+\n        | # em-dash between words\n          (?<=%(wp)s) -{2,} (?=\\w)\n        | # word, possibly hyphenated\n          %(nws)s+? (?:\n            # hyphenated word\n              -(?: (?<=%(lt)s{2}-) | (?<=%(lt)s-%(lt)s-))\n              (?= %(lt)s -? %(lt)s)\n            | # end of word\n              (?=%(ws)s|\\Z)\n            | # em-dash\n              (?<=%(wp)s) (?=-{2,}\\w)\n            )\n        )\n_munge_whitespace(text : string) -> string\n\n        Munge whitespace in text: expand tabs and convert all other\n        whitespace characters to spaces.  Eg. " foo\\tbar\\n\\nbaz"\n        becomes " foo    bar  baz".\n        \n\t\n\x0b\x0c\r '
    )
    assert (
        var_13
        == '\n        ( # any whitespace\n          %(ws)s+\n        | # em-dash between words\n          (?<=%(wp)s) -{2,} (?=\\w)\n        | # word, possibly hyphenated\n          %(nws)s+? (?:\n            # hyphenated word\n              -(?: (?<=%(lt)s{2}-) | (?<=%(lt)s-%(lt)s-))\n              (?= %(lt)s -? %(lt)s)\n            | # end of word\n              (?=%(ws)s|\\Z)\n            | # em-dash\n              (?<=%(wp)s) (?=-{2,}\\w)\n            )\n        )\n_munge_whitespace(text : string) -> string\n\n        Munge whitespace in text: expand tabs and convert all other\n        whitespace characters to spaces.  Eg. " foo\\tbar\\n\\nbaz"\n        becomes " foo    bar  baz".\n\n\n\x0b\x0c\r '
    )
    subject_textwrap_.shorten(text=var_13, width=-3742)
