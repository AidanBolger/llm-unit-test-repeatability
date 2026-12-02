#  This file was automatically generated using Pynguin.

import pytest
import sys
import subject_textwrap

subject_textwrap_ = sys.modules["subject_textwrap"]
import re


def test_0():
    var_25 = subject_textwrap_.fill(text="fill")
    assert var_25 == "fill"


def test_1():
    var_0 = subject_textwrap_.TextWrapper(
        width=(-117, "4PHsg=x\t"),
        initial_indent={},
        subsequent_indent=1490.85,
        expand_tabs=set(),
        fix_sentence_endings=complex(-3615.1, -3103.1),
        break_long_words="[\\w!\"\\'&.,?].Text wrapping and filling.\n. ",
        placeholder=b"\x9f",
    )
    assert var_0.replace_whitespace is True
    assert var_0.drop_whitespace is True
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


def test_2():
    subject_textwrap_.wrap(
        text="Collapse and truncate the given text to fit in the given width.\n\n    The text first has its whitespace collapsed.  If it then fits in\n    the *width*, it is returned as is.  Otherwise, as many words\n    as possible are joined and then the placeholder is appended::\n\n        >>> textwrap.shorten(\"Hello  world!\", width=12)\n        'Hello world!'\n        >>> textwrap.shorten(\"Hello  world!\", width=11)\n        'Hello [...]'\n    -\t\n\x0b\x0c\r "
    )


@pytest.mark.xfail(strict=True)
def test_3():
    subject_textwrap_.indent(text=[False, 123, -187], prefix=())


@pytest.mark.xfail(strict=True)
def test_4():
    subject_textwrap_.indent(text="2L_\r\x0b-\r\rcDI[]`@i3?j", prefix=-1210.87)


@pytest.mark.xfail(strict=True)
def test_5():
    subject_textwrap_.indent(
        text="__main__.Collapse and truncate the given text to fit in the given width.\n\n    The text first has its whitespace collapsed.  If it then fits in\n    the *width*, it is returned as is.  Otherwise, as many words\n    as possible are joined and then the placeholder is appended::\n\n        >>> textwrap.shorten(\"Hello  world!\", width=12)\n        'Hello world!'\n        >>> textwrap.shorten(\"Hello  world!\", width=11)\n        'Hello [...]'\n    ",
        prefix=True,
        predicate="Z",
    )


@pytest.mark.xfail(strict=True)
def test_6():
    subject_textwrap_.fill(text="-wp", width=-624.92)


def test_7():
    var_12 = subject_textwrap_.dedent(text='5gl"\\FWb')
    assert var_12 == '5gl"\\FWb'


@pytest.mark.xfail(strict=True)
def test_8():
    var_0 = subject_textwrap_.TextWrapper(
        width=(-117, "4PHsg=x\t"),
        initial_indent={},
        subsequent_indent=1490.85,
        expand_tabs=set(),
        fix_sentence_endings=complex(-3615.1, -3103.1),
        break_long_words="[\\w!\"\\'&.,?].Text wrapping and filling.\n. ",
        placeholder=b"\x9f",
    )
    assert var_0.replace_whitespace is True
    assert var_0.drop_whitespace is True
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
    var_0.wrap(
        text={
            '_fix_sentence_endings(chunks : [string])\n\n        Correct for sentence endings buried in \'chunks\'.  Eg. when the\n        original text contains "... foo.\\nBar ...", munge_whitespace()\n        and split() will convert that to [..., "foo.", " ", "Bar", ...]\n        which has one too few spaces; this method simply changes the one\n        space to two.\n        ': "L:\\w(RB",
            "[^\\d\\W]": False,
        }
    )


@pytest.mark.xfail(strict=True)
def test_9():
    subject_textwrap_.shorten(text=3, width=(1230, True))


def test_10():
    var_12 = subject_textwrap_.dedent(
        text='fill(text : string) -> string\n\n        Reformat the single paragraph in \'text\' to fit in lines of no\n        more than \'self.width\' columns, and return a new string\n        containing the entire wrapped paragraph.\n         _fix_sentence_endings(chunks : [string])\n\n        Correct for sentence endings buried in \'chunks\'.  Eg. when the\n        original text contains "... foo.\\nBar ...", munge_whitespace()\n        and split() will convert that to [..., "foo.", " ", "Bar", ...]\n        which has one too few spaces; this method simply changes the one\n        space to two.\n         fill'
    )
    assert (
        var_12
        == 'fill(text : string) -> string\n\n        Reformat the single paragraph in \'text\' to fit in lines of no\n        more than \'self.width\' columns, and return a new string\n        containing the entire wrapped paragraph.\n         _fix_sentence_endings(chunks : [string])\n\n        Correct for sentence endings buried in \'chunks\'.  Eg. when the\n        original text contains "... foo.\\nBar ...", munge_whitespace()\n        and split() will convert that to [..., "foo.", " ", "Bar", ...]\n        which has one too few spaces; this method simply changes the one\n        space to two.\n         fill'
    )


def test_11():
    var_35 = subject_textwrap_.TextWrapper(width=2, break_on_hyphens=64)
    assert var_35.initial_indent == ""
    assert var_35.subsequent_indent == ""
    assert var_35.expand_tabs is True
    assert var_35.replace_whitespace is True
    assert var_35.fix_sentence_endings is False
    assert var_35.break_long_words is True
    assert var_35.drop_whitespace is True
    assert var_35.tabsize == 8
    assert var_35.placeholder == " [...]"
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
    var_35.wrap(text="-DvRa;<!W%QC")


@pytest.mark.xfail(strict=True)
def test_12():
    var_29 = subject_textwrap_.TextWrapper(
        initial_indent=b"C\x93\xbep\x06fb\xc0!",
        expand_tabs=complex(306.479, -1500.8),
        max_lines={},
    )
    assert var_29.width == 70
    assert var_29.subsequent_indent == ""
    assert var_29.replace_whitespace is True
    assert var_29.fix_sentence_endings is False
    assert var_29.break_long_words is True
    assert var_29.drop_whitespace is True
    assert var_29.break_on_hyphens is True
    assert var_29.tabsize == 8
    assert var_29.placeholder == " [...]"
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
    var_29.fill(text="(i]{~q=a@5`wi")


@pytest.mark.xfail(strict=True)
def test_13():
    var_31 = repr
    var_32 = subject_textwrap_.TextWrapper(
        expand_tabs=None,
        replace_whitespace=False,
        break_long_words=(2132.8,),
        break_on_hyphens=var_31,
        max_lines=-4470,
        placeholder=None,
    )
    assert var_32.width == 70
    assert var_32.initial_indent == ""
    assert var_32.subsequent_indent == ""
    assert var_32.fix_sentence_endings is False
    assert var_32.drop_whitespace is True
    assert var_32.tabsize == 8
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
    var_32.wrap(text="-DvRa;<!W%QC")


@pytest.mark.xfail(strict=True)
def test_14():
    var_31 = repr
    var_32 = subject_textwrap_.TextWrapper(
        initial_indent=-3863,
        fix_sentence_endings=var_31,
        break_long_words={},
        break_on_hyphens=None,
    )
    assert var_32.width == 70
    assert var_32.subsequent_indent == ""
    assert var_32.expand_tabs is True
    assert var_32.replace_whitespace is True
    assert var_32.drop_whitespace is True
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
    var_32.wrap(text="-DvRa;<!W%QC")


@pytest.mark.xfail(strict=True)
def test_15():
    var_35 = subject_textwrap_.TextWrapper(
        initial_indent=-674.66,
        fix_sentence_endings=complex(389.7306, -336.1),
        break_long_words=subject_textwrap_.dedent,
    )
    assert var_35.width == 70
    assert var_35.subsequent_indent == ""
    assert var_35.expand_tabs is True
    assert var_35.replace_whitespace is True
    assert var_35.drop_whitespace is True
    assert var_35.break_on_hyphens is True
    assert var_35.tabsize == 8
    assert var_35.placeholder == " [...]"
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
    var_35.wrap(text="F@Fq>=v}Jd)PG.\\\t_")


@pytest.mark.xfail(strict=True)
def test_16():
    var_35 = subject_textwrap_.TextWrapper(fix_sentence_endings=34, drop_whitespace={})
    assert var_35.width == 70
    assert var_35.initial_indent == ""
    assert var_35.subsequent_indent == ""
    assert var_35.expand_tabs is True
    assert var_35.replace_whitespace is True
    assert var_35.break_long_words is True
    assert var_35.break_on_hyphens is True
    assert var_35.tabsize == 8
    assert var_35.placeholder == " [...]"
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
    var_36 = var_35.wrap(text="-DvRa;<!W%QC")
    subject_textwrap_.wrap(text=var_36, width=int)


def test_17():
    var_25 = subject_textwrap_.fill(text="")
    assert var_25 == ""
    var_38 = subject_textwrap_.dedent(text=var_25)
    assert var_38 == ""
