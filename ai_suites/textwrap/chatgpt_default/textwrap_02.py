import pytest

import subject_textwrap


def test_textwrapper_defaults():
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
        "Hello",
        "world",
    ]
    assert subject_textwrap.wrap("", width=10) == []


def test_fill_basic():
    assert subject_textwrap.fill("Hello world", width=20) == "Hello world"
    assert subject_textwrap.fill("Hello world", width=5) == "Hello\nworld"
    assert subject_textwrap.fill("", width=10) == ""


def test_wrap_collapses_whitespace():
    assert subject_textwrap.wrap("  hello   world  ", width=20) == [
        "hello world"
    ]
    assert subject_textwrap.wrap("hello\nworld", width=20) == [
        "hello world"
    ]
    assert subject_textwrap.wrap("hello\tworld", width=20) == [
        "hello world"
    ]


def test_whitespace_expansion():
    wrapper = subject_textwrap.TextWrapper()
    assert wrapper._munge_whitespace("foo\tbar") == "foo     bar"
    assert wrapper._munge_whitespace("foo\nbar") == "foo bar"

    wrapper = subject_textwrap.TextWrapper(expand_tabs=False)
    assert wrapper._munge_whitespace("foo\tbar") == "foo bar"

    wrapper = subject_textwrap.TextWrapper(
        expand_tabs=False,
        replace_whitespace=False,
    )
    assert wrapper._munge_whitespace("foo\tbar\nbaz") == "foo\tbar\nbaz"


def test_custom_tabsize():
    wrapper = subject_textwrap.TextWrapper(tabsize=4)
    assert wrapper._munge_whitespace("a\tb") == "a   b"


def test_unicode_nonbreaking_whitespace_is_preserved():
    wrapper = subject_textwrap.TextWrapper(width=20)
    assert wrapper.wrap("hello\u00a0world") == ["hello\u00a0world"]


def test_initial_and_subsequent_indents():
    wrapper = subject_textwrap.TextWrapper(
        width=10,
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
        subsequent_indent=">",
    )
    assert wrapper.wrap("abc def") == [">>abc", ">def"]


def test_break_long_words():
    wrapper = subject_textwrap.TextWrapper(width=4)
    assert wrapper.wrap("abcdefgh") == ["abcd", "efgh"]


def test_preserve_long_words_when_breaking_disabled():
    wrapper = subject_textwrap.TextWrapper(
        width=4,
        break_long_words=False,
    )
    assert wrapper.wrap("abcde f") == ["abcde", "f"]


def test_break_long_words_with_hyphens():
    wrapper = subject_textwrap.TextWrapper(width=6)
    assert wrapper.wrap("abc-defgh") == ["abc-", "defgh"]


def test_break_on_hyphens_disabled():
    wrapper = subject_textwrap.TextWrapper(
        width=6,
        break_on_hyphens=False,
    )
    assert wrapper.wrap("abc-defgh") == ["abc-de", "fgh"]


def test_drop_whitespace():
    wrapper = subject_textwrap.TextWrapper(width=5)
    assert wrapper.wrap("one   two") == ["one", "two"]

    wrapper = subject_textwrap.TextWrapper(
        width=5,
        drop_whitespace=False,
    )
    assert wrapper.wrap("one   two") == ["one  ", " two"]


def test_sentence_endings():
    wrapper = subject_textwrap.TextWrapper(
        width=30,
        fix_sentence_endings=True,
    )
    assert wrapper.wrap("Hello. World!") == ["Hello.  World!"]

    assert wrapper.wrap("Hello! Next?") == ["Hello!  Next?"]


def test_sentence_endings_require_lowercase_preceding_letter():
    wrapper = subject_textwrap.TextWrapper(
        width=30,
        fix_sentence_endings=True,
    )
    assert wrapper.wrap("HELLO. World") == ["HELLO. World"]


def test_wrap_and_fill_agree():
    text = "The quick brown fox jumps over the lazy dog."
    wrapper = subject_textwrap.TextWrapper(width=12)
    assert wrapper.fill(text) == "\n".join(wrapper.wrap(text))


def test_wrap_rejects_nonpositive_width():
    for width in (0, -1, -10):
        with pytest.raises(ValueError, match="invalid width"):
            subject_textwrap.wrap("hello world", width=width)


def test_fill_rejects_nonpositive_width():
    with pytest.raises(ValueError, match="invalid width"):
        subject_textwrap.fill("hello", width=0)


def test_max_lines_truncates_with_placeholder():
    wrapper = subject_textwrap.TextWrapper(
        width=12,
        max_lines=1,
    )
    assert wrapper.wrap("one two three four") == ["one [...]"]


def test_max_lines_multiple_lines():
    wrapper = subject_textwrap.TextWrapper(
        width=12,
        max_lines=2,
    )
    result = wrapper.wrap("one two three four five six")
    assert result == ["one two", "three [...]"]
    assert len(result) == 2


def test_max_lines_without_truncation():
    wrapper = subject_textwrap.TextWrapper(
        width=20,
        max_lines=2,
    )
    assert wrapper.wrap("one two") == ["one two"]


def test_custom_placeholder():
    wrapper = subject_textwrap.TextWrapper(
        width=10,
        max_lines=1,
        placeholder="...",
    )
    assert wrapper.wrap("one two three") == ["one..."]


def test_placeholder_too_large_raises():
    wrapper = subject_textwrap.TextWrapper(
        width=5,
        max_lines=1,
        placeholder="123456",
    )
    with pytest.raises(ValueError, match="placeholder too large"):
        wrapper.wrap("hello world")


def test_placeholder_accounts_for_initial_indent():
    wrapper = subject_textwrap.TextWrapper(
        width=6,
        initial_indent=">>",
        max_lines=1,
        placeholder=" [...]",
    )
    with pytest.raises(ValueError, match="placeholder too large"):
        wrapper.wrap("hello world")


def test_max_lines_zero_uses_initial_indent_for_validation():
    wrapper = subject_textwrap.TextWrapper(
        width=6,
        initial_indent=">>",
        max_lines=0,
        placeholder=" [...]",
    )
    with pytest.raises(ValueError, match="placeholder too large"):
        wrapper.wrap("hello")


def test_convenience_functions_forward_options():
    assert subject_textwrap.wrap(
        "abcdefgh",
        width=4,
        break_long_words=False,
    ) == ["abcdefgh"]

    assert subject_textwrap.fill(
        "one two three",
        width=7,
        initial_indent="> ",
    ) == "> one\n  two\n  three"


def test_shorten_collapses_whitespace():
    assert subject_textwrap.shorten("  Hello   world!  ", 20) == "Hello world!"
    assert subject_textwrap.shorten("Hello  world!", 12) == "Hello world!"


def test_shorten_truncates_to_width():
    assert subject_textwrap.shorten("Hello  world!", 11) == "Hello [...]"
    assert subject_textwrap.shorten("Hello world", 5) == "Hello [...]"


def test_shorten_custom_placeholder():
    assert subject_textwrap.shorten(
        "one two three",
        9,
        placeholder="...",
    ) == "one two..."


def test_shorten_empty_text():
    assert subject_textwrap.shorten("", 10) == ""
    assert subject_textwrap.shorten("   \t\n ", 10) == ""


def test_shorten_exact_width():
    assert subject_textwrap.shorten("Hello world", 11) == "Hello world"


def test_dedent_removes_common_spaces():
    assert subject_textwrap.dedent(
        "    hello\n    world\n"
    ) == "hello\nworld\n"


def test_dedent_removes_common_tabs():
    assert subject_textwrap.dedent(
        "\thello\n\tworld\n"
    ) == "hello\nworld\n"


def test_dedent_handles_mixed_indentation():
    assert subject_textwrap.dedent(
        "    hello\n  world\n"
    ) == "  hello\nworld\n"


def test_dedent_tabs_and_spaces_are_not_equivalent():
    text = "  hello\n\tworld\n"
    assert subject_textwrap.dedent(text) == text


def test_dedent_normalizes_blank_lines():
    assert subject_textwrap.dedent(
        "    hello\n    \n    world\n"
    ) == "hello\n\nworld\n"


def test_dedent_handles_unindented_lines():
    text = "    hello\nworld\n    again"
    assert subject_textwrap.dedent(text) == text


def test_dedent_empty_and_whitespace_only_strings():
    assert subject_textwrap.dedent("") == ""
    assert subject_textwrap.dedent("   \n\t\n") == "\n\n"


def test_dedent_preserves_relative_indentation():
    assert subject_textwrap.dedent(
        "    first\n      second\n    third\n"
    ) == "first\n  second\nthird\n"


def test_indent_prefixes_nonempty_lines():
    assert subject_textwrap.indent(
        "one\ntwo\nthree",
        "> ",
    ) == "> one\n> two\n> three"


def test_indent_skips_empty_lines():
    assert subject_textwrap.indent(
        "one\n\ntwo\n",
        "> ",
    ) == "> one\n\n> two\n"


def test_indent_skips_whitespace_only_lines_by_default():
    assert subject_textwrap.indent(
        "one\n   \n\ttwo\n",
        "> ",
    ) == "> one\n   \n>\ttwo\n"


def test_indent_empty_string():
    assert subject_textwrap.indent("", "> ") == ""


def test_indent_custom_predicate():
    result = subject_textwrap.indent(
        "one\ntwo\nthree\n",
        "> ",
        predicate=lambda line: "two" in line,
    )
    assert result == "one\n> two\nthree\n"


def test_indent_predicate_can_select_blank_lines():
    result = subject_textwrap.indent(
        "one\n\ntwo",
        "> ",
        predicate=lambda line: not line.strip(),
    )
    assert result == "one\n> \ntwo"


def test_indent_preserves_line_endings():
    text = "one\r\ntwo\nthree"
    assert subject_textwrap.indent(
        text,
        "> ",
    ) == "> one\r\n> two\n> three"


def test_split_chunks():
    wrapper = subject_textwrap.TextWrapper()
    assert wrapper._split_chunks("hello world") == [
        "hello",
        " ",
        "world",
    ]


def test_split_on_hyphens():
    wrapper = subject_textwrap.TextWrapper()
    assert wrapper._split("goof-ball") == ["goof-", "ball"]

    wrapper = subject_textwrap.TextWrapper(break_on_hyphens=False)
    assert wrapper._split("goof-ball") == ["goof-ball"]


def test_split_preserves_whitespace_chunks():
    wrapper = subject_textwrap.TextWrapper()
    assert wrapper._split("hello \t world") == [
        "hello",
        " \t ",
        "world",
    ]


def test_fix_sentence_endings_mutates_chunks():
    wrapper = subject_textwrap.TextWrapper(fix_sentence_endings=True)
    chunks = ["Hello.", " ", "World"]
    wrapper._fix_sentence_endings(chunks)
    assert chunks == ["Hello.", "  ", "World"]


def test_fix_sentence_endings_does_not_change_non_sentence_chunks():
    wrapper = subject_textwrap.TextWrapper(fix_sentence_endings=True)
    chunks = ["Hello", " ", "World"]
    wrapper._fix_sentence_endings(chunks)
    assert chunks == ["Hello", " ", "World"]


def test_textwrapper_instance_can_be_reconfigured():
    wrapper = subject_textwrap.TextWrapper(width=20)
    assert wrapper.wrap("hello world") == ["hello world"]

    wrapper.width = 5
    assert wrapper.wrap("hello world") == ["hello", "world"]


def test_wrap_preserves_punctuation():
    assert subject_textwrap.wrap(
        "Hello, world! How are you?",
        width=20,
    ) == ["Hello, world! How", "are you?"]


def test_multiple_consecutive_hyphens():
    wrapper = subject_textwrap.TextWrapper(width=10)
    assert wrapper.wrap("hello -- world") == ["hello --", "world"]


def test_whitespace_only_input():
    assert subject_textwrap.wrap("   \t\n  ", width=10) == []
    assert subject_textwrap.fill("   \t\n  ", width=10) == ""


def test_drop_whitespace_preserves_internal_spacing():
    wrapper = subject_textwrap.TextWrapper(width=20)
    assert wrapper.wrap("one   two") == ["one   two"]


def test_placeholder_can_be_empty():
    wrapper = subject_textwrap.TextWrapper(
        width=5,
        max_lines=1,
        placeholder="",
    )
    assert wrapper.wrap("one two three") == ["one"]