#  This file was automatically generated using Pynguin.

import pytest
import sys
import subject_textwrap

subject_textwrap_ = sys.modules["subject_textwrap"]
import re


def test_0():
    var_39 = subject_textwrap_.fill(text="+")
    assert var_39 == "+"


@pytest.mark.xfail(strict=True)
def test_1():
    subject_textwrap_.indent(text=subject_textwrap_.dedent, prefix=-1344.38)


def test_2():
    var_40 = subject_textwrap_.TextWrapper(
        subsequent_indent=b">\xee\x17",
        fix_sentence_endings=set,
        break_long_words=lambda *args, **kwargs: "G\n&@q-GKTq]L\x0b",
        drop_whitespace=(),
        placeholder=2143,
    )
    assert var_40.width == 70
    assert var_40.initial_indent == ""
    assert var_40.expand_tabs is True
    assert var_40.replace_whitespace is True
    assert var_40.break_on_hyphens is True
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


def test_3():
    var_42 = subject_textwrap_.dedent(text='baz".::baz".')
    assert var_42 == 'baz".::baz".'


def test_4():
    var_50 = subject_textwrap_.TextWrapper(
        subsequent_indent="6~?r'}O\r%tu",
        fix_sentence_endings=str,
        drop_whitespace={},
        tabsize=[],
        placeholder=None,
    )
    assert var_50.width == 70
    assert var_50.initial_indent == ""
    assert var_50.expand_tabs is True
    assert var_50.replace_whitespace is True
    assert var_50.break_long_words is True
    assert var_50.break_on_hyphens is True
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
    subject_textwrap_.wrap(text=" NsSDnywM")


def test_5():
    var_1 = 62
    var_54 = subject_textwrap_.shorten(
        text='_munge_whitespace(text : string) -> string\n\n        Munge whitespace in text: expand tabs and convert all other\n        whitespace characters to spaces.  Eg. " foo\\tbar\\n\\nbaz"\n        becomes " foo    bar  baz".\n        ',
        width=var_1,
    )
    assert var_54 == "_munge_whitespace(text : string) -> string Munge [...]"


@pytest.mark.xfail(strict=True)
def test_6():
    subject_textwrap_.indent(text=tuple, prefix=-1973.94, predicate="Pr~F\x0c[3")


def test_7():
    var_1 = 2425
    var_2 = subject_textwrap_.shorten(
        text='_munge_whitespace(text : string) -> string\n\n        Munge whitespace in text: expand tabs and convert all other\n        whitespace characters to spaces.  Eg. " foo\\tbar\\n\\nbaz"\n        becomes " foo    bar  baz".\n        ',
        width=var_1,
    )
    assert (
        var_2
        == '_munge_whitespace(text : string) -> string Munge whitespace in text: expand tabs and convert all other whitespace characters to spaces. Eg. " foo\\tbar\\n\\nbaz" becomes " foo bar baz".'
    )


@pytest.mark.xfail(strict=True)
def test_8():
    var_0 = subject_textwrap_.TextWrapper(
        initial_indent=lambda *args, **kwargs: [],
        replace_whitespace=0,
        drop_whitespace=tuple,
        break_on_hyphens=set,
        placeholder={},
    )
    assert var_0.width == 70
    assert var_0.subsequent_indent == ""
    assert var_0.expand_tabs is True
    assert var_0.fix_sentence_endings is False
    assert var_0.break_long_words is True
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
    var_0.wrap(text=b"/\x9c")


def test_9():
    var_1 = 63
    var_54 = subject_textwrap_.shorten(
        text='_munge_whitespace(text : string) -> string\n\n        Munge whitespace in text: expand tabs and convert all other\n        whitespace characters to spaces.  Eg. " foo\\tbar\\n\\nbaz"\n        becomes " foo    bar  baz".\n        ',
        width=var_1,
    )
    assert var_54 == "_munge_whitespace(text : string) -> string Munge [...]"


@pytest.mark.xfail(strict=True)
def test_10():
    var_1 = -145
    subject_textwrap_.shorten(
        text='_munge_whitespace(text : string) -> string\n\n        Munge whitespace in text: expand tabs and convert all other\n        whitespace characters to spaces.  Eg. " foo\\tbar\\n\\nbaz"\n        becomes " foo    bar  baz".\n        ',
        width=var_1,
    )


@pytest.mark.xfail(strict=True)
def test_11():
    subject_textwrap_.indent(text=b"\x8d\xcd\xb8m@\nP\xb0\xca,", prefix=set())


@pytest.mark.xfail(strict=True)
def test_12():
    var_45 = lambda *args, **kwargs: "+ ~(wa%E"
    var_46 = subject_textwrap_.TextWrapper(
        expand_tabs=None,
        fix_sentence_endings=var_45,
        break_long_words=b"u\xb2\x9d\xa0ADI\xd6a\xda",
        break_on_hyphens=(3,),
        placeholder=complex(964.713423, -3452.6971),
    )
    assert var_46.width == 70
    assert var_46.initial_indent == ""
    assert var_46.subsequent_indent == ""
    assert var_46.replace_whitespace is True
    assert var_46.drop_whitespace is True
    assert var_46.tabsize == 8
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
    var_46.wrap(text=var_45)


def test_13():
    var_1 = 2452
    var_2 = subject_textwrap_.shorten(
        text='_munge_whitespace(text : string) -> string\n\n        Munge whitespace in text: expand tabs and convert all other\n        whitespace characters to spaces.  Eg. " foo\\tbar\\n\\nbaz"\n        becomes " foo    bar  baz".\n        ',
        width=var_1,
    )
    assert (
        var_2
        == '_munge_whitespace(text : string) -> string Munge whitespace in text: expand tabs and convert all other whitespace characters to spaces. Eg. " foo\\tbar\\n\\nbaz" becomes " foo bar baz".'
    )
    var_49 = subject_textwrap_.fill(text=var_2)
    assert (
        var_49
        == '_munge_whitespace(text : string) -> string Munge whitespace in text:\nexpand tabs and convert all other whitespace characters to spaces. Eg.\n" foo\\tbar\\n\\nbaz" becomes " foo bar baz".'
    )


def test_14():
    var_43 = repr
    var_44 = subject_textwrap_.TextWrapper(
        replace_whitespace="\t\n\x0b\x0c\r ",
        fix_sentence_endings=var_43,
        break_long_words=var_43,
        drop_whitespace=1953.18,
        placeholder=complex(281.0, -83.51942),
    )
    assert var_44.width == 70
    assert var_44.initial_indent == ""
    assert var_44.subsequent_indent == ""
    assert var_44.expand_tabs is True
    assert var_44.break_on_hyphens is True
    assert var_44.tabsize == 8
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
    var_44.wrap(text='#"c#')


def test_15():
    var_1 = 2452
    var_49 = subject_textwrap_.shorten(
        text='_munge_whitespace(text : string) -> string\n\n        Munge whitespace in text: expand tabs and convert all other\n        whitespace characters to spaces.  Eg. " foo\\tbar\\n\\nbaz"\n        becomes " foo    bar  baz".\n        ',
        width=var_1,
    )
    assert (
        var_49
        == '_munge_whitespace(text : string) -> string Munge whitespace in text: expand tabs and convert all other whitespace characters to spaces. Eg. " foo\\tbar\\n\\nbaz" becomes " foo bar baz".'
    )
    var_50 = lambda *args, **kwargs: "9O"
    var_51 = subject_textwrap_.TextWrapper(
        initial_indent=var_49,
        expand_tabs=var_49,
        fix_sentence_endings=var_50,
        break_long_words=var_1,
    )
    assert var_51.width == 70
    assert var_51.replace_whitespace is True
    assert var_51.drop_whitespace is True
    assert var_51.break_on_hyphens is True
    assert var_51.tabsize == 8
    assert var_51.placeholder == " [...]"
    assert subject_textwrap_.TextWrapper.sentence_end_re == re.compile(
        "[a-z][\\.\\!\\?][\\\"\\']?\\Z"
    )
    var_52 = var_51.fill(text="TextWrapper+Eg.+shorten")
    assert (
        var_52
        == '_munge_whitespace(text : string) -> string Munge whitespace in text: expand tabs and convert all other whitespace characters to spaces. Eg. " foo\\tbar\\n\\nbaz" becomes " foo bar baz".T\nextWrapper+Eg.+shorten'
    )


def test_16():
    var_1 = 18
    var_57 = subject_textwrap_.shorten(
        text='_munge_whitespace(text : string) -> string\n\n        Munge whitespace in text: expand tabs and convert all other\n        whitespace characters to spaces.  Eg. " foo\\tbar\\n\\nbaz"\n        becomes " foo    bar  baz".\n        ',
        width=var_1,
    )
    assert var_57 == "[...]"


@pytest.mark.xfail(strict=True)
def test_17():
    var_1 = 1
    subject_textwrap_.shorten(
        text='_munge_whitespace(text : string) -> string\n\n        Munge whitespace in text: expand tabs and convert all other\n        whitespace characters to spaces.  Eg. " foo\\tbar\\n\\nbaz"\n        becomes " foo    bar  baz".\n        ',
        width=var_1,
    )


def test_18():
    var_42 = subject_textwrap_.dedent(text="zCGU|@{>=5Xj\n$}TW")
    assert var_42 == "zCGU|@{>=5Xj\n$}TW"


def test_19():
    var_1 = 179
    var_2 = subject_textwrap_.shorten(
        text='_munge_whitespace(text : string) -> string\n\n        Munge whitespace in text: expand tabs and convert all other\n        whitespace characters to spaces.  Eg. " foo\\tbar\\n\\nbaz"\n        becomes " foo    bar  baz".\n        ',
        width=var_1,
    )
    assert (
        var_2
        == '_munge_whitespace(text : string) -> string Munge whitespace in text: expand tabs and convert all other whitespace characters to spaces. Eg. " foo\\tbar\\n\\nbaz" becomes " foo [...]'
    )


def test_20():
    var_1 = 2446
    var_50 = subject_textwrap_.shorten(
        text='_munge_whitespace(text : string) -> string\n\n        Munge whitespace in text: expand tabs and convert all other\n        whitespace characters to spaces.  Eg. " foo\\tbar\\n\\nbaz"\n        becomes " foo    bar  baz".\n        ',
        width=var_1,
    )
    assert (
        var_50
        == '_munge_whitespace(text : string) -> string Munge whitespace in text: expand tabs and convert all other whitespace characters to spaces. Eg. " foo\\tbar\\n\\nbaz" becomes " foo bar baz".'
    )
    var_51 = lambda *args, **kwargs: "9O"
    var_52 = subject_textwrap_.TextWrapper(
        initial_indent=var_50,
        expand_tabs=var_50,
        fix_sentence_endings=var_51,
        break_long_words=var_1,
    )
    assert var_52.width == 70
    assert var_52.subsequent_indent == ""
    assert var_52.replace_whitespace is True
    assert var_52.drop_whitespace is True
    assert var_52.break_on_hyphens is True
    assert var_52.tabsize == 8
    assert var_52.placeholder == " [...]"
    assert subject_textwrap_.TextWrapper.sentence_end_re == re.compile(
        "[a-z][\\.\\!\\?][\\\"\\']?\\Z"
    )
    var_52.wrap(text=var_50)
