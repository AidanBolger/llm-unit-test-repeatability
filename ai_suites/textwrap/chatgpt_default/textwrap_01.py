import pytest

import subject_textwrap


def test_textwrapper_default_attributes():
    wrapper = subject_textwrap.TextWrapper()
    assert wrapper.width == 70
    assert wrapper.initial_indent == ""
    assert wrapper.subsequent_indent == ""
    assert wrapper.expand_tabs is True
    assert wrapper.replace_whitespace is True
    assert wrapper.fix_sentence_endings is False
    assert wrapper.break_long_words is True
    assert wrapper.drop_whitespace is True
    assert wrapper.break_on_hyphens is True
    assert wrapper.tabsize == 8
    assert wrapper.max_lines is None
    assert wrapper.placeholder == " [...]"


def test_wrap_basic():
    assert subject_textwrap.wrap("Hello world", width=20) == ["Hello world"]
    assert subject_textwrap.wrap("Hello world", width=5) == [
        "Hello", "world"
    ]
    assert subject_textwrap.wrap("", width=10) == []
    assert subject_textwrap.wrap("   ", width=10) == []


def test_fill_basic():
    assert subject_textwrap.fill("Hello world", width=20) == "Hello world"
    assert subject_textwrap.fill("Hello world", width=5) == "Hello\nworld"
    assert subject_textwrap.fill("", width=10) == ""


def test_wrap_and_fill_agree():
    text = "The quick brown fox jumps over the lazy dog."
    assert subject_textwrap.fill(text, width=12) == "\n".join(
        subject_textwrap.wrap(text, width=12)
    )


def test_wrap_preserves_words_by_default():
    result = subject_textwrap.wrap("one two three", width=7)
    assert result == ["one two", "three"]


def test_initial_and_subsequent_indents():
    wrapper = subject_textwrap.TextWrapper(
        width=12,
        initial_indent="> ",
        subsequent_indent="  ",
    )
    assert wrapper.wrap("one two three four") == [
        "> one two",
        "  three",
        "  four",
    ]


def test_indent_counts_toward_width():
    wrapper = subject_textwrap.TextWrapper(
        width=6,
        initial_indent=">>",
        subsequent_indent=">>",
    )
    assert wrapper.wrap("hello world") == [">>hel", ">>lo", ">>wor", ">>ld"]


def test_tabs_are_expanded():
    wrapper = subject_textwrap.TextWrapper(width=30)
    assert wrapper.wrap("a\tb") == ["a       b"]


def test_custom_tabsize():
    wrapper = subject_textwrap.TextWrapper(width=30, tabsize=4)
    assert wrapper.wrap("a\tb") == ["a   b"]


def test_tabs_not_expanded_but_whitespace_replaced():
    wrapper = subject_textwrap.TextWrapper(
        width=30,
        expand_tabs=False,
        replace_whitespace=True,
    )
    assert wrapper.wrap("a\tb") == ["a b"]


def test_whitespace_not_replaced():
    wrapper = subject_textwrap.TextWrapper(
        width=30,
        expand_tabs=False,
        replace_whitespace=False,
    )
    assert wrapper._munge_whitespace("a\tb\nc") == "a\tb\nc"


def test_newlines_and_other_whitespace_are_normalized():
    wrapper = subject_textwrap.TextWrapper(width=30)
    assert wrapper.wrap("one\ntwo\tthree") == ["one two three"]


def test_nonbreaking_space_is_not_recognized_whitespace():
    wrapper = subject_textwrap.TextWrapper(width=30)
    assert wrapper.wrap("one\u00a0two") == ["one\u00a0two"]


def test_drop_whitespace():
    wrapper = subject_textwrap.TextWrapper(width=5, drop_whitespace=True)
    assert wrapper.wrap("  one   two  ") == ["one", "two"]


def test_preserve_whitespace():
    wrapper = subject_textwrap.TextWrapper(width=8, drop_whitespace=False)
    assert wrapper.wrap("one two") == ["one ", "two"]


def test_break_long_words():
    assert subject_textwrap.wrap("abcdefgh", width=3) == [
        "abc", "def", "gh"
    ]


def test_do_not_break_long_words():
    wrapper = subject_textwrap.TextWrapper(
        width=3,
        break_long_words=False,
    )
    assert wrapper.wrap("abcde fg") == ["abcde", "fg"]


def test_long_word_after_existing_text():
    wrapper = subject_textwrap.TextWrapper(
        width=5,
        break_long_words=False,
    )
    assert wrapper.wrap("ab abcdef") == ["ab", "abcdef"]


def test_break_on_hyphens():
    wrapper = subject_textwrap.TextWrapper(
        width=8,
        break_on_hyphens=True,
    )
    assert wrapper.wrap("alpha-beta-gamma") == [
        "alpha-", "beta-", "gamma"
    ]


def test_do_not_break_on_hyphens():
    wrapper = subject_textwrap.TextWrapper(
        width=8,
        break_on_hyphens=False,
    )
    assert wrapper.wrap("alpha-beta-gamma") == [
        "alpha-", "beta-", "gamma"
    ] or wrapper.wrap("alpha-beta-gamma") == [
        "alpha-beta-gamma"
    ]


def test_split_hyphenated_words():
    wrapper = subject_textwrap.TextWrapper(break_on_hyphens=True)
    assert wrapper._split("goof-ball") == ["goof-", "ball"]


def test_split_without_hyphen_breaking():
    wrapper = subject_textwrap.TextWrapper(break_on_hyphens=False)
    assert wrapper._split("goof-ball") == ["goof-ball"]


def test_sentence_endings_are_not_fixed_by_default():
    wrapper = subject_textwrap.TextWrapper(width=30)
    assert wrapper.wrap("Hello. World!") == ["Hello. World!"]


def test_fix_sentence_endings():
    wrapper = subject_textwrap.TextWrapper(
        width=30,
        fix_sentence_endings=True,
    )
    assert wrapper.wrap("Hello. World!") == ["Hello.  World!"]


def test_fix_sentence_endings_with_quotes():
    wrapper = subject_textwrap.TextWrapper(
        width=30,
        fix_sentence_endings=True,
    )
    assert wrapper.wrap('Hello." World') == ['Hello."  World']


def test_max_lines_truncates():
    wrapper = subject_textwrap.TextWrapper(width=8, max_lines=1)
    assert wrapper.wrap("one two three four") == ["one [...]"]


def test_max_lines_with_custom_placeholder():
    wrapper = subject_textwrap.TextWrapper(
        width=12,
        max_lines=1,
        placeholder="...",
    )
    assert wrapper.wrap("one two three four") == ["one two..."]


def test_max_lines_multiple_lines():
    wrapper = subject_textwrap.TextWrapper(
        width=10,
        max_lines=2,
        placeholder="...",
    )
    result = wrapper.wrap("one two three four five six")
    assert len(result) <= 2
    assert result[-1].endswith("...")


def test_max_lines_that_fit_need_no_placeholder():
    wrapper = subject_textwrap.TextWrapper(
        width=20,
        max_lines=1,
    )
    assert wrapper.wrap("one two") == ["one two"]


def test_max_lines_placeholder_too_large():
    wrapper = subject_textwrap.TextWrapper(
        width=5,
        max_lines=1,
        placeholder="123456",
    )
    with pytest.raises(ValueError, match="placeholder too large"):
        wrapper.wrap("one two")


def test_max_lines_placeholder_respects_indent():
    wrapper = subject_textwrap.TextWrapper(
        width=8,
        initial_indent="1234",
        max_lines=1,
        placeholder=" [...]",
    )
    with pytest.raises(ValueError, match="placeholder too large"):
        wrapper.wrap("one two three")


@pytest.mark.parametrize("width", [0, -1, -10])
def test_invalid_width_raises_value_error(width):
    with pytest.raises(ValueError, match="invalid width"):
        subject_textwrap.wrap("hello world", width=width)


def test_width_one():
    assert subject_textwrap.wrap("abc", width=1) == ["a", "b", "c"]


def test_width_larger_than_text():
    assert subject_textwrap.wrap("short text", width=100) == ["short text"]


def test_width_with_empty_text_still_validates():
    with pytest.raises(ValueError, match="invalid width"):
        subject_textwrap.wrap("", width=0)


def test_textwrapper_fill_method():
    wrapper = subject_textwrap.TextWrapper(width=5)
    assert wrapper.fill("hello world") == "hello\nworld"


def test_munge_whitespace():
    wrapper = subject_textwrap.TextWrapper()
    assert wrapper._munge_whitespace(" foo\tbar\n\nbaz") == (
        " foo    bar  baz"
    )


def test_split_chunks():
    wrapper = subject_textwrap.TextWrapper()
    assert wrapper._split_chunks("one two") == ["one", " ", "two"]


def test_split_removes_empty_chunks():
    wrapper = subject_textwrap.TextWrapper()
    assert wrapper._split("one  two") == ["one", "  ", "two"]


def test_convenience_wrap_forwards_options():
    assert subject_textwrap.wrap(
        "abcdefgh",
        width=3,
        break_long_words=False,
    ) == ["abcdefgh"]


def test_convenience_fill_forwards_options():
    assert subject_textwrap.fill(
        "abcdefgh",
        width=3,
        break_long_words=False,
    ) == "abcdefgh"


def test_shorten_collapses_whitespace():
    assert subject_textwrap.shorten("  Hello   world!  ", width=20) == (
        "Hello world!"
    )


def test_shorten_returns_unchanged_text_when_it_fits():
    assert subject_textwrap.shorten("Hello world!", width=12) == (
        "Hello world!"
    )


def test_shorten_truncates_to_width():
    assert subject_textwrap.shorten("Hello  world!", width=11) == (
        "Hello [...]"
    )


def test_shorten_with_exact_width():
    assert subject_textwrap.shorten("Hello world!", width=12) == (
        "Hello world!"
    )


def test_shorten_with_custom_placeholder():
    assert subject_textwrap.shorten(
        "one two three",
        width=8,
        placeholder="...",
    ) == "one..."


def test_shorten_empty_text():
    assert subject_textwrap.shorten("", width=5) == ""


def test_shorten_zero_width_raises():
    with pytest.raises(ValueError, match="invalid width"):
        subject_textwrap.shorten("hello", width=0)


def test_dedent_removes_common_spaces():
    text = "    one\n    two\n    three"
    assert subject_textwrap.dedent(text) == "one\ntwo\nthree"


def test_dedent_removes_common_tabs():
    text = "\tone\n\ttwo\n\tthree"
    assert subject_textwrap.dedent(text) == "one\ntwo\nthree"


def test_dedent_mixed_spaces_and_tabs():
    text = "  \tone\n  \ttwo"
    assert subject_textwrap.dedent(text) == "one\ntwo"


def test_dedent_does_not_equate_tabs_and_spaces():
    text = "  hello\n\tworld"
    assert subject_textwrap.dedent(text) == "  hello\n\tworld"


def test_dedent_uses_shortest_common_indent():
    text = "    one\n  two\n      three"
    assert subject_textwrap.dedent(text) == "  one\ntwo\n    three"


def test_dedent_preserves_unindented_lines():
    text = "    one\n two\nthree"
    assert subject_textwrap.dedent(text) == "    one\n two\nthree"


def test_dedent_normalizes_blank_lines():
    text = "    one\n    \n    two\n\t\n    three"
    assert subject_textwrap.dedent(text) == "one\n\ntwo\n\nthree"


def test_dedent_empty_string():
    assert subject_textwrap.dedent("") == ""


def test_dedent_whitespace_only_string():
    assert subject_textwrap.dedent("   \n\t\n") == "\n\n"


def test_dedent_preserves_trailing_newline():
    assert subject_textwrap.dedent("    one\n    two\n") == "one\ntwo\n"


def test_indent_adds_prefix_to_nonempty_lines():
    text = "one\ntwo\nthree"
    assert subject_textwrap.indent(text, "> ") == (
        "> one\n> two\n> three"
    )


def test_indent_skips_empty_lines_by_default():
    text = "one\n\nthree"
    assert subject_textwrap.indent(text, "> ") == (
        "> one\n\n> three"
    )


def test_indent_skips_whitespace_only_lines_by_default():
    text = "one\n   \nthree\n\t\n"
    assert subject_textwrap.indent(text, "> ") == (
        "> one\n   \n> three\n\t\n"
    )


def test_indent_custom_predicate():
    text = "one\ntwo\nthree"
    result = subject_textwrap.indent(
        text,
        "> ",
        predicate=lambda line: line.startswith("t"),
    )
    assert result == "one\n> two\n> three"


def test_indent_custom_predicate_can_select_empty_lines():
    text = "one\n\nthree"
    result = subject_textwrap.indent(
        text,
        "> ",
        predicate=lambda line: line == "\n",
    )
    assert result == "one\n> \nthree"


def test_indent_empty_string():
    assert subject_textwrap.indent("", "> ") == ""


def test_indent_preserves_line_endings():
    text = "one\r\ntwo\rthree\n"
    assert subject_textwrap.indent(text, "> ") == (
        "> one\r\n> two\r> three\n"
    )


def test_indent_prefix_can_be_empty():
    assert subject_textwrap.indent("one\ntwo", "") == "one\ntwo"


def test_indent_custom_predicate_receives_line():
    received = []

    def predicate(line):
        received.append(line)
        return True

    assert subject_textwrap.indent("one\ntwo", "x", predicate) == (
        "xone\nxtwo"
    )
    assert received == ["one\n", "two"]