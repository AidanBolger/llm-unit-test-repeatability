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
        "Hello", "world"
    ]
    assert subject_textwrap.wrap("", width=10) == []
    assert subject_textwrap.wrap("hello", width=5) == ["hello"]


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
    assert subject_textwrap.wrap("hello\r\nworld", width=20) == [
        "hello world"
    ]


def test_whitespace_expansion():
    assert subject_textwrap.wrap("a\tb", width=20) == ["a       b"]
    assert subject_textwrap.wrap(
        "a\tb", width=20, expand_tabs=False
    ) == ["a b"]
    assert subject_textwrap.wrap(
        "a\tb", width=20, expand_tabs=False,
        replace_whitespace=False
    ) == ["a\tb"]


def test_custom_tabsize():
    assert subject_textwrap.wrap(
        "a\tb", width=20, tabsize=4
    ) == ["a   b"]


@pytest.mark.parametrize(
    "character",
    ["\t", "\n", "\x0b", "\x0c", "\r", " "],
)
def test_recognized_whitespace_is_replaced(character):
    assert subject_textwrap.wrap(
        f"a{character}b", width=20
    ) == ["a b"]


def test_nonbreaking_space_is_preserved():
    assert subject_textwrap.wrap("a\u00a0b", width=20) == ["a\u00a0b"]


def test_initial_and_subsequent_indents():
    assert subject_textwrap.wrap(
        "one two three four",
        width=10,
        initial_indent="> ",
        subsequent_indent="  ",
    ) == ["> one two", "  three", "  four"]


def test_indent_counts_toward_width():
    assert subject_textwrap.wrap(
        "hello world", width=8, initial_indent=">>"
    ) == [">> hello", "world"]


def test_break_long_words():
    assert subject_textwrap.wrap("abcdefgh", width=3) == [
        "abc", "def", "gh"
    ]
    assert subject_textwrap.wrap(
        "abcdefgh", width=3, break_long_words=False
    ) == ["abcdefgh"]


def test_long_words_with_existing_line_content():
    assert subject_textwrap.wrap(
        "a abcdef", width=4
    ) == ["a", "abcd", "ef"]


def test_zero_or_negative_width_raises():
    for width in (0, -1, -10):
        with pytest.raises(ValueError, match="invalid width"):
            subject_textwrap.wrap("hello", width=width)


def test_width_one():
    assert subject_textwrap.wrap("abc", width=1) == ["a", "b", "c"]


def test_drop_whitespace():
    assert subject_textwrap.wrap(
        "one   two", width=4, drop_whitespace=True
    ) == ["one", "two"]

    assert subject_textwrap.wrap(
        "one   two", width=4, drop_whitespace=False
    ) == ["one ", "  ", "two"]


def test_break_on_hyphens():
    assert subject_textwrap.wrap(
        "hello-world", width=7, break_on_hyphens=True
    ) == ["hello-", "world"]

    assert subject_textwrap.wrap(
        "hello-world", width=7, break_on_hyphens=False
    ) == ["hello-w", "orld"]


def test_sentence_endings():
    assert subject_textwrap.wrap(
        "Hello. World!", width=30, fix_sentence_endings=True
    ) == ["Hello.  World!"]

    assert subject_textwrap.wrap(
        "Hello. World!", width=30, fix_sentence_endings=False
    ) == ["Hello. World!"]


def test_sentence_endings_with_quotes():
    assert subject_textwrap.wrap(
        'hello." next',
        width=30,
        fix_sentence_endings=True,
    ) == ['hello."  next']


def test_sentence_endings_only_recognize_lowercase_ascii():
    assert subject_textwrap.wrap(
        "Hello. World", width=30, fix_sentence_endings=True
    ) == ["Hello. World"]


def test_max_lines_truncation():
    assert subject_textwrap.wrap(
        "one two three four five",
        width=10,
        max_lines=1,
    ) == ["one [...]"]

    assert subject_textwrap.wrap(
        "one two three four five",
        width=10,
        max_lines=2,
    ) == ["one two", "three [...]"]


def test_max_lines_none_does_not_truncate():
    assert subject_textwrap.wrap(
        "one two three four",
        width=7,
        max_lines=None,
    ) == ["one two", "three", "four"]


def test_custom_placeholder():
    assert subject_textwrap.wrap(
        "one two three four",
        width=10,
        max_lines=1,
        placeholder="...",
    ) == ["one two..."]


def test_placeholder_too_large_raises():
    with pytest.raises(ValueError, match="placeholder too large"):
        subject_textwrap.wrap(
            "hello world",
            width=5,
            max_lines=1,
            placeholder="123456",
        )


def test_placeholder_size_uses_relevant_indent():
    with pytest.raises(ValueError, match="placeholder too large"):
        subject_textwrap.wrap(
            "hello world",
            width=8,
            initial_indent="1234",
            placeholder=" [...]",
            max_lines=1,
        )

    assert subject_textwrap.wrap(
        "hello world",
        width=8,
        initial_indent="1234",
        subsequent_indent="",
        placeholder=" [...]",
        max_lines=2,
    )


def test_max_lines_one_uses_initial_indent():
    assert subject_textwrap.wrap(
        "one two three",
        width=12,
        initial_indent="> ",
        max_lines=1,
    ) == ["> one two [...]"]


def test_convenience_wrap_accepts_wrapper_options():
    assert subject_textwrap.wrap(
        "hello world",
        width=8,
        initial_indent="> ",
        subsequent_indent="  ",
    ) == ["> hello", "  world"]


def test_convenience_fill_accepts_wrapper_options():
    assert subject_textwrap.fill(
        "hello world",
        width=8,
        initial_indent="> ",
        subsequent_indent="  ",
    ) == "> hello\n  world"


def test_wrap_and_fill_are_consistent():
    text = "one two three four five"
    wrapped = subject_textwrap.wrap(text, width=8)
    filled = subject_textwrap.fill(text, width=8)
    assert filled == "\n".join(wrapped)


def test_shorten_collapses_whitespace():
    assert subject_textwrap.shorten(
        "  Hello   world!  ", width=20
    ) == "Hello world!"


def test_shorten_exact_width():
    assert subject_textwrap.shorten(
        "Hello world!", width=12
    ) == "Hello world!"


def test_shorten_truncates():
    assert subject_textwrap.shorten(
        "Hello world!", width=11
    ) == "Hello [...]"

    assert subject_textwrap.shorten(
        "Hello world!", width=5
    ) == "[...]"


def test_shorten_custom_placeholder():
    assert subject_textwrap.shorten(
        "one two three",
        width=9,
        placeholder="...",
    ) == "one..."


def test_shorten_empty_text():
    assert subject_textwrap.shorten("", width=10) == ""
    assert subject_textwrap.shorten("   \t\n ", width=10) == ""


def test_shorten_invalid_width():
    with pytest.raises(ValueError, match="invalid width"):
        subject_textwrap.shorten("hello", width=0)


def test_dedent_common_spaces():
    assert subject_textwrap.dedent(
        "    hello\n    world\n"
    ) == "hello\nworld\n"


def test_dedent_common_tabs():
    assert subject_textwrap.dedent(
        "\thello\n\tworld\n"
    ) == "hello\nworld\n"


def test_dedent_mixed_indentation():
    assert subject_textwrap.dedent(
        "  hello\n    world\n"
    ) == "hello\n  world\n"


def test_dedent_tabs_and_spaces_are_not_equivalent():
    text = "  hello\n\tworld\n"
    assert subject_textwrap.dedent(text) == text


def test_dedent_blank_lines():
    assert subject_textwrap.dedent(
        "    hello\n    \n    world\n"
    ) == "hello\n\nworld\n"


def test_dedent_empty_and_unindented_text():
    assert subject_textwrap.dedent("") == ""
    assert subject_textwrap.dedent("hello\nworld\n") == "hello\nworld\n"


def test_dedent_all_blank_lines():
    assert subject_textwrap.dedent("   \n\t\n") == "\n\n"


def test_indent_all_nonempty_lines_by_default():
    assert subject_textwrap.indent(
        "hello\nworld\n", "> "
    ) == "> hello\n> world\n"


def test_indent_skips_empty_lines():
    assert subject_textwrap.indent(
        "hello\n\nworld\n", "> "
    ) == "> hello\n\n> world\n"


def test_indent_skips_whitespace_only_lines():
    assert subject_textwrap.indent(
        "hello\n   \n\t\nworld",
        "> ",
    ) == "> hello\n   \n\t\n> world"


def test_indent_custom_predicate():
    assert subject_textwrap.indent(
        "hello\nworld\n",
        "> ",
        predicate=lambda line: line.startswith("h"),
    ) == "> hello\nworld\n"


def test_indent_custom_predicate_can_select_blank_lines():
    assert subject_textwrap.indent(
        "hello\n\nworld",
        "> ",
        predicate=lambda line: not line.strip(),
    ) == "hello\n> \nworld"


def test_indent_empty_text():
    assert subject_textwrap.indent("", "> ") == ""


def test_indent_without_trailing_newline():
    assert subject_textwrap.indent(
        "hello", "> "
    ) == "> hello"


def test_indent_preserves_line_endings():
    assert subject_textwrap.indent(
        "hello\r\nworld\r",
        "> ",
    ) == "> hello\r\n> world\r"


def test_wrapper_fill_matches_wrap():
    wrapper = subject_textwrap.TextWrapper(width=6)
    text = "alpha beta gamma"
    assert wrapper.fill(text) == "\n".join(wrapper.wrap(text))


def test_wrapper_methods_do_not_modify_configuration():
    wrapper = subject_textwrap.TextWrapper(width=5)
    assert wrapper.wrap("hello world") == ["hello", "world"]
    assert wrapper.width == 5
    assert wrapper.initial_indent == ""
    assert wrapper.subsequent_indent == ""


def test_textwrapper_munge_whitespace():
    wrapper = subject_textwrap.TextWrapper()
    assert wrapper._munge_whitespace(" foo\tbar\n\nbaz") == (
        " foo    bar  baz"
    )


def test_textwrapper_split_chunks():
    wrapper = subject_textwrap.TextWrapper()
    assert wrapper._split_chunks("hello world") == [
        "hello", " ", "world"
    ]


def test_textwrapper_split_hyphenated_chunks():
    wrapper = subject_textwrap.TextWrapper()
    assert wrapper._split("goof-ball") == ["goof-", "ball"]

    wrapper.break_on_hyphens = False
    assert wrapper._split("goof-ball") == ["goof-ball"]


def test_textwrapper_fix_sentence_endings_mutates_chunks():
    wrapper = subject_textwrap.TextWrapper(fix_sentence_endings=True)
    chunks = ["Hello.", " ", "World"]
    wrapper._fix_sentence_endings(chunks)
    assert chunks == ["Hello.", "  ", "World"]


def test_textwrapper_wrap_uses_updated_options():
    wrapper = subject_textwrap.TextWrapper(width=5)
    assert wrapper.wrap("hello world") == ["hello", "world"]

    wrapper.width = 20
    assert wrapper.wrap("hello world") == ["hello world"]


def test_textwrapper_invalid_width_raises():
    wrapper = subject_textwrap.TextWrapper(width=0)
    with pytest.raises(ValueError):
        wrapper.wrap("hello")


def test_textwrapper_fill_returns_string():
    wrapper = subject_textwrap.TextWrapper(width=5)
    result = wrapper.fill("hello world")
    assert isinstance(result, str)
    assert result == "hello\nworld"


def test_all_exported_names_are_available():
    for name in (
        "TextWrapper",
        "wrap",
        "fill",
        "dedent",
        "indent",
        "shorten",
    ):
        assert hasattr(subject_textwrap, name)


def test_all_contains_public_api():
    assert subject_textwrap.__all__ == [
        "TextWrapper",
        "wrap",
        "fill",
        "dedent",
        "indent",
        "shorten",
    ]