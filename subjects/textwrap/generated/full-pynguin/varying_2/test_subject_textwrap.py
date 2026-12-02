#  This file was automatically generated using Pynguin.

import pytest
import sys
import subject_textwrap

subject_textwrap_ = sys.modules["subject_textwrap"]
import re


def test_0():
    var_0 = subject_textwrap_.fill(
        text="\n        ( # any whitespace\n          %(ws)s+\n        | # em-dash between words\n          (?<=%(wp)s) -{2,} (?=\\w)\n        | # word, possibly hyphenated\n          %(nws)s+? (?:\n            # hyphenated word\n              -(?: (?<=%(lt)s{2}-) | (?<=%(lt)s-%(lt)s-))\n              (?= %(lt)s -? %(lt)s)\n            | # end of word\n              (?=%(ws)s|\\Z)\n            | # em-dash\n              (?<=%(wp)s) (?=-{2,}\\w)\n            )\n        )-_split(text : string) -> [string]\n\n        Split the text to wrap into indivisible chunks.  Chunks are\n        not quite the same as words; see _wrap_chunks() for full\n        details.  As an example, the text\n          Look, goof-ball -- use the -b option!\n        breaks into the following chunks:\n          'Look,', ' ', 'goof-', 'ball', ' ', '--', ' ',\n          'use', ' ', 'the', ' ', '-b', ' ', 'option!'\n        if break_on_hyphens is True, or in:\n          'Look,', ' ', 'goof-ball', ' ', '--', ' ',\n          'use', ' ', 'the', ' ', '-b', ' ', option!'\n        otherwise.\n        -Remove any common leading whitespace from every line in `text`.\n\n    This can be used to make triple-quoted strings line up with the left\n    edge of the display, while still presenting them in the source code\n    in indented form.\n\n    Note that tabs and spaces are both treated as whitespace, but they\n    are not equal: the lines \"  hello\" and \"\\thello\" are\n    considered to have no common leading whitespace.\n\n    Entirely blank lines are normalized to a newline character.\n    -lt"
    )
    assert (
        var_0
        == "         ( # any whitespace           %(ws)s+         | # em-dash\nbetween words           (?<=%(wp)s) -{2,} (?=\\w)         | # word,\npossibly hyphenated           %(nws)s+? (?:             # hyphenated\nword               -(?: (?<=%(lt)s{2}-) | (?<=%(lt)s-%(lt)s-))\n(?= %(lt)s -? %(lt)s)             | # end of word\n(?=%(ws)s|\\Z)             | # em-dash               (?<=%(wp)s)\n(?=-{2,}\\w)             )         )-_split(text : string) -> [string]\nSplit the text to wrap into indivisible chunks.  Chunks are\nnot quite the same as words; see _wrap_chunks() for full\ndetails.  As an example, the text           Look, goof-ball -- use the\n-b option!         breaks into the following chunks:\n'Look,', ' ', 'goof-', 'ball', ' ', '--', ' ',           'use', ' ',\n'the', ' ', '-b', ' ', 'option!'         if break_on_hyphens is True,\nor in:           'Look,', ' ', 'goof-ball', ' ', '--', ' ',\n'use', ' ', 'the', ' ', '-b', ' ', option!'         otherwise.\n-Remove any common leading whitespace from every line in `text`.\nThis can be used to make triple-quoted strings line up with the left\nedge of the display, while still presenting them in the source code\nin indented form.      Note that tabs and spaces are both treated as\nwhitespace, but they     are not equal: the lines \"  hello\" and\n\"\\thello\" are     considered to have no common leading whitespace.\nEntirely blank lines are normalized to a newline character.     -lt"
    )


@pytest.mark.xfail(strict=True)
def test_1():
    subject_textwrap_.indent(
        text=lambda *args, **kwargs: 1, prefix="/:zz~x;\x0beA8u:lqh"
    )


def test_2():
    var_44 = subject_textwrap_.TextWrapper()
    assert var_44.width == 70
    assert var_44.initial_indent == ""
    assert var_44.subsequent_indent == ""
    assert var_44.expand_tabs is True
    assert var_44.replace_whitespace is True
    assert var_44.fix_sentence_endings is False
    assert var_44.break_long_words is True
    assert var_44.drop_whitespace is True
    assert var_44.break_on_hyphens is True
    assert var_44.tabsize == 8
    assert var_44.placeholder == " [...]"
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
    var_4 = subject_textwrap_.dedent(text="+k2!\t$\n,VnV_`e@!cR5")
    assert var_4 == "+k2!\t$\n,VnV_`e@!cR5"


@pytest.mark.xfail(strict=True)
def test_4():
    var_29 = hash
    subject_textwrap_.wrap(text=var_29)


@pytest.mark.xfail(strict=True)
def test_5():
    subject_textwrap_.shorten(text=(2806,), width=[])


@pytest.mark.xfail(strict=True)
def test_6():
    subject_textwrap_.indent(
        text=b"P\xde-\xc1\xa1\xff\xd3",
        prefix=complex(-592.249615, -290.0),
        predicate=4081,
    )


@pytest.mark.xfail(strict=True)
def test_7():
    subject_textwrap_.indent(text=b"X\xe8_\xa8\xb9!", prefix=[1673, -968])


@pytest.mark.xfail(strict=True)
def test_8():
    subject_textwrap_.indent(text="\x0c9[lL|LE(I\x0b/{l0'f(I", prefix=())


@pytest.mark.xfail(strict=True)
def test_9():
    var_0 = subject_textwrap_.fill(
        text="\n        ( # any whitespace\n          %(ws)s+\n        | # em-dash between words\n          (?<=%(wp)s) -{2,} (?=\\w)\n        | # word, possibly hyphenated\n          %(nws)s+? (?:\n            # hyphenated word\n              -(?: (?<=%(lt)s{2}-) | (?<=%(lt)s-%(lt)s-))\n              (?= %(lt)s -? %(lt)s)\n            | # end of word\n              (?=%(ws)s|\\Z)\n            | # em-dash\n              (?<=%(wp)s) (?=-{2,}\\w)\n            )\n        )-_split(text : string) -> [string]\n\n        Split the text to wrap into indivisible chunks.  Chunks are\n        not quite the same as words; see _wrap_chunks() for full\n        details.  As an example, the text\n          Look, goof-ball -- use the -b option!\n        breaks into the following chunks:\n          'Look,', ' ', 'goof-', 'ball', ' ', '--', ' ',\n          'use', ' ', 'the', ' ', '-b', ' ', 'option!'\n        if break_on_hyphens is True, or in:\n          'Look,', ' ', 'goof-ball', ' ', '--', ' ',\n          'use', ' ', 'the', ' ', '-b', ' ', option!'\n        otherwise.\n        -Remove any common leading whitespace from every line in `text`.\n\n    This can be used to make triple-quoted strings line up with the left\n    edge of the display, while still presenting them in the source code\n    in indented form.\n\n    Note that tabs and spaces are both treated as whitespace, but they\n    are not equal: the lines \"  hello\" and \"\\thello\" are\n    considered to have no common leading whitespace.\n\n    Entirely blank lines are normalized to a newline character.\n    -lt"
    )
    assert (
        var_0
        == "         ( # any whitespace           %(ws)s+         | # em-dash\nbetween words           (?<=%(wp)s) -{2,} (?=\\w)         | # word,\npossibly hyphenated           %(nws)s+? (?:             # hyphenated\nword               -(?: (?<=%(lt)s{2}-) | (?<=%(lt)s-%(lt)s-))\n(?= %(lt)s -? %(lt)s)             | # end of word\n(?=%(ws)s|\\Z)             | # em-dash               (?<=%(wp)s)\n(?=-{2,}\\w)             )         )-_split(text : string) -> [string]\nSplit the text to wrap into indivisible chunks.  Chunks are\nnot quite the same as words; see _wrap_chunks() for full\ndetails.  As an example, the text           Look, goof-ball -- use the\n-b option!         breaks into the following chunks:\n'Look,', ' ', 'goof-', 'ball', ' ', '--', ' ',           'use', ' ',\n'the', ' ', '-b', ' ', 'option!'         if break_on_hyphens is True,\nor in:           'Look,', ' ', 'goof-ball', ' ', '--', ' ',\n'use', ' ', 'the', ' ', '-b', ' ', option!'         otherwise.\n-Remove any common leading whitespace from every line in `text`.\nThis can be used to make triple-quoted strings line up with the left\nedge of the display, while still presenting them in the source code\nin indented form.      Note that tabs and spaces are both treated as\nwhitespace, but they     are not equal: the lines \"  hello\" and\n\"\\thello\" are     considered to have no common leading whitespace.\nEntirely blank lines are normalized to a newline character.     -lt"
    )
    var_1 = subject_textwrap_.TextWrapper(
        width=False, expand_tabs=None, max_lines=var_0
    )
    assert var_1.fix_sentence_endings is False
    assert var_1.break_long_words is True
    assert var_1.break_on_hyphens is True
    assert var_1.tabsize == 8
    assert var_1.placeholder == " [...]"
    assert subject_textwrap_.TextWrapper.sentence_end_re == re.compile(
        "[a-z][\\.\\!\\?][\\\"\\']?\\Z"
    )
    var_21 = subject_textwrap_.TextWrapper(break_on_hyphens=-109)
    assert var_21.width == 70
    assert var_21.expand_tabs is True
    var_1.fill(text={})


@pytest.mark.xfail(strict=True)
def test_10():
    var_0 = subject_textwrap_.TextWrapper(
        subsequent_indent=["otherwise. lt"],
        expand_tabs=[],
        replace_whitespace=None,
        break_long_words="\"\\thello\"-',-\n    Object for wrapping/filling text.  The public interface consists of\n    the wrap() and fill() methods; the other methods are just there for\n    subclasses to override in order to tweak the default behaviour.\n    If you want to completely replace the main wrapping algorithm,\n    you'll probably have to override _wrap_chunks().\n\n    Several instance attributes control various aspects of wrapping:\n      width (default: 70)\n        the maximum width of wrapped lines (unless break_long_words\n        is false)\n      initial_indent (default: \"\")\n        string that will be prepended to the first line of wrapped\n        output.  Counts towards the line's width.\n      subsequent_indent (default: \"\")\n        string that will be prepended to all lines save the first\n        of wrapped output; also counts towards each line's width.\n      expand_tabs (default: true)\n        Expand tabs in input text to spaces before further processing.\n        Each tab will become 0 .. 'tabsize' spaces, depending on its position\n        in its line.  If false, each tab is treated as a single character.\n      tabsize (default: 8)\n        Expand tabs in input text to 0 .. 'tabsize' spaces, unless\n        'expand_tabs' is false.\n      replace_whitespace (default: true)\n        Replace all whitespace characters in the input text by spaces\n        after tab expansion.  Note that if expand_tabs is false and\n        replace_whitespace is true, every tab will be converted to a\n        single space!\n      fix_sentence_endings (default: false)\n        Ensure that sentence-ending punctuation is always followed\n        by two spaces.  Off by default because the algorithm is\n        (unavoidably) imperfect.\n      break_long_words (default: true)\n        Break words longer than 'width'.  If false, those words will not\n        be broken, and some lines might be longer than 'width'.\n      break_on_hyphens (default: true)\n        Allow breaking hyphenated words. If true, wrapping will occur\n        preferably on whitespaces and right after hyphens part of\n        compound words.\n      drop_whitespace (default: true)\n        Drop leading and trailing whitespace from lines.\n      max_lines (default: None)\n        Truncate wrapped lines.\n      placeholder (default: ' [...]')\n        Append to the last line of truncated text.\n    ",
        drop_whitespace=(),
        placeholder=-185,
    )
    assert var_0.width == 70
    assert var_0.initial_indent == ""
    assert var_0.fix_sentence_endings is False
    assert var_0.break_on_hyphens is True
    assert var_0.tabsize == 8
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


@pytest.mark.xfail(strict=True)
def test_11():
    var_4 = subject_textwrap_.dedent(text="+k2!\t$\n,VnV_`e@!cR5")
    assert var_4 == "+k2!\t$\n,VnV_`e@!cR5"
    var_28 = subject_textwrap_.TextWrapper(
        width={"wrap": -3381.83}, expand_tabs="[^\nword", replace_whitespace=var_4
    )
    assert var_28.initial_indent == ""
    assert var_28.subsequent_indent == ""
    assert var_28.fix_sentence_endings is False
    assert var_28.break_long_words is True
    assert var_28.drop_whitespace is True
    assert var_28.break_on_hyphens is True
    assert var_28.tabsize == 8
    assert var_28.placeholder == " [...]"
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
    subject_textwrap_.shorten(text=var_4, width=-829)


def test_12():
    var_0 = subject_textwrap_.fill(
        text="\n        ( # any whitespace\n          %(ws)s+\n        | # em-dash between words\n          (?<=%(wp)s) -{2,} (?=\\w)\n        | # word, possibly hyphenated\n          %(nws)s+? (?:\n            # hyphenated word\n              -(?: (?<=%(lt)s{2}-) | (?<=%(lt)s-%(lt)s-))\n              (?= %(lt)s -? %(lt)s)\n            | # end of word\n              (?=%(ws)s|\\Z)\n            | # em-dash\n              (?<=%(wp)s) (?=-{2,}\\w)\n            )\n        )-_split(text : string) -> [string]\n\n        Split the text to wrap into indivisible chunks.  Chunks are\n        not quite the same as words; see _wrap_chunks() for full\n        details.  As an example, the text\n          Look, goof-ball -- use the -b option!\n        breaks into the following chunks:\n          'Look,', ' ', 'goof-', 'ball', ' ', '--', ' ',\n          'use', ' ', 'the', ' ', '-b', ' ', 'option!'\n        if break_on_hyphens is True, or in:\n          'Look,', ' ', 'goof-ball', ' ', '--', ' ',\n          'use', ' ', 'the', ' ', '-b', ' ', option!'\n        otherwise.\n        -Remove any common leading whitespace from every line in `text`.\n\n    This can be used to make triple-quoted strings line up with the left\n    edge of the display, while still presenting them in the source code\n    in indented form.\n\n    Note that tabs and spaces are both treated as whitespace, but they\n    are not equal: the lines \"  hello\" and \"\\thello\" are\n    considered to have no common leading whitespace.\n\n    Entirely blank lines are normalized to a newline character.\n    -lt"
    )
    assert (
        var_0
        == "         ( # any whitespace           %(ws)s+         | # em-dash\nbetween words           (?<=%(wp)s) -{2,} (?=\\w)         | # word,\npossibly hyphenated           %(nws)s+? (?:             # hyphenated\nword               -(?: (?<=%(lt)s{2}-) | (?<=%(lt)s-%(lt)s-))\n(?= %(lt)s -? %(lt)s)             | # end of word\n(?=%(ws)s|\\Z)             | # em-dash               (?<=%(wp)s)\n(?=-{2,}\\w)             )         )-_split(text : string) -> [string]\nSplit the text to wrap into indivisible chunks.  Chunks are\nnot quite the same as words; see _wrap_chunks() for full\ndetails.  As an example, the text           Look, goof-ball -- use the\n-b option!         breaks into the following chunks:\n'Look,', ' ', 'goof-', 'ball', ' ', '--', ' ',           'use', ' ',\n'the', ' ', '-b', ' ', 'option!'         if break_on_hyphens is True,\nor in:           'Look,', ' ', 'goof-ball', ' ', '--', ' ',\n'use', ' ', 'the', ' ', '-b', ' ', option!'         otherwise.\n-Remove any common leading whitespace from every line in `text`.\nThis can be used to make triple-quoted strings line up with the left\nedge of the display, while still presenting them in the source code\nin indented form.      Note that tabs and spaces are both treated as\nwhitespace, but they     are not equal: the lines \"  hello\" and\n\"\\thello\" are     considered to have no common leading whitespace.\nEntirely blank lines are normalized to a newline character.     -lt"
    )
    var_21 = subject_textwrap_.dedent(text=var_0)
    assert (
        var_21
        == "         ( # any whitespace           %(ws)s+         | # em-dash\nbetween words           (?<=%(wp)s) -{2,} (?=\\w)         | # word,\npossibly hyphenated           %(nws)s+? (?:             # hyphenated\nword               -(?: (?<=%(lt)s{2}-) | (?<=%(lt)s-%(lt)s-))\n(?= %(lt)s -? %(lt)s)             | # end of word\n(?=%(ws)s|\\Z)             | # em-dash               (?<=%(wp)s)\n(?=-{2,}\\w)             )         )-_split(text : string) -> [string]\nSplit the text to wrap into indivisible chunks.  Chunks are\nnot quite the same as words; see _wrap_chunks() for full\ndetails.  As an example, the text           Look, goof-ball -- use the\n-b option!         breaks into the following chunks:\n'Look,', ' ', 'goof-', 'ball', ' ', '--', ' ',           'use', ' ',\n'the', ' ', '-b', ' ', 'option!'         if break_on_hyphens is True,\nor in:           'Look,', ' ', 'goof-ball', ' ', '--', ' ',\n'use', ' ', 'the', ' ', '-b', ' ', option!'         otherwise.\n-Remove any common leading whitespace from every line in `text`.\nThis can be used to make triple-quoted strings line up with the left\nedge of the display, while still presenting them in the source code\nin indented form.      Note that tabs and spaces are both treated as\nwhitespace, but they     are not equal: the lines \"  hello\" and\n\"\\thello\" are     considered to have no common leading whitespace.\nEntirely blank lines are normalized to a newline character.     -lt"
    )


@pytest.mark.xfail(strict=True)
def test_13():
    var_4 = subject_textwrap_.dedent(text="+k2!\t$\n,VnV_`e@!cR5")
    assert var_4 == "+k2!\t$\n,VnV_`e@!cR5"
    var_28 = subject_textwrap_.TextWrapper(
        width=float,
        drop_whitespace=lambda *args, **kwargs: True,
        break_on_hyphens=var_4,
    )
    assert var_28.initial_indent == ""
    assert var_28.subsequent_indent == ""
    assert var_28.expand_tabs is True
    assert var_28.replace_whitespace is True
    assert var_28.fix_sentence_endings is False
    assert var_28.break_long_words is True
    assert var_28.tabsize == 8
    assert var_28.placeholder == " [...]"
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
    var_28.fill(text=var_4)


def test_14():
    var_0 = subject_textwrap_.fill(text="EMhM\x0c0b5yA", width=True)
    assert var_0 == "E\nM\nh\nM\n0\nb\n5\ny\nA"
