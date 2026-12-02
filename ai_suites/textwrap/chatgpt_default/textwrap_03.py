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
    assert subject_textwrap.wrap("Hello world", width=5) == [
        "Hello",
        "world",
    ]


def test_wrap_empty_and_whitespace_only():
    assert subject_textwrap.wrap("") == []
    assert subject_textwrap.wrap("   \t\n  ") == []


def test_wrap_single_word():
    assert subject_textwrap.wrap("hello", width=10) == ["hello"]


def test_wrap_preserves_words_and_spacing():
    assert subject_textwrap.wrap(
        "one two three", width=7
    ) == ["one two", "three"]


def test_fill_joins_wrapped_lines_with_newlines():
    assert subject_textwrap.fill("one two three", width=7) == (
        "one two\nthree"
    )


def test_wrap_and_fill_convenience_functions_match_wrapper():
    text = "The quick brown fox jumps over the lazy dog."

    wrapper = subject_textwrap.TextWrapper(width=12)

    assert subject_textwrap.wrap(text, width=12) == wrapper.wrap(text)
    assert subject_textwrap.fill(text, width=12) == wrapper.fill(text)


def test_initial_and_subsequent_indent():
    wrapper = subject_textwrap.TextWrapper(
        width=10,
        initial_indent="> ",
        subsequent_indent="  ",
    )

    assert wrapper.wrap("one two three") == [
        "> one two",
        "  three",
    ]


def test_indent_counts_toward_width():
    wrapper = subject_textwrap.TextWrapper(
        width=6,
        initial_indent=">>>",
        subsequent_indent=">>>",
    )

    assert wrapper.wrap("abcdef") == [
        ">>>abc",
        ">>>def",
    ]


def test_tabs_are_expanded_by_default():
    wrapper = subject_textwrap.TextWrapper(width=20)

    assert wrapper.wrap("a\tb") == ["a       b"]


def test_custom_tabsize():
    wrapper = subject_textwrap.TextWrapper(width=20, tabsize=4)

    assert wrapper.wrap("a\tb") == ["a   b"]


def test_expand_tabs_false():
    wrapper = subject_textwrap.TextWrapper(
        width=20,
        expand_tabs=False,
        replace_whitespace=False,
    )

    assert wrapper.wrap("a\tb") == ["a\tb"]


def test_tabs_replaced_when_expansion_disabled():
    wrapper = subject_textwrap.TextWrapper(
        width=20,
        expand_tabs=False,
        replace_whitespace=True,
    )

    assert wrapper.wrap("a\tb") == ["a b"]


@pytest.mark.parametrize(
    "character",
    ["\n", "\r", "\v", "\f", "\t"],
)
def test_whitespace_characters_are_normalized(character):
    wrapper = subject_textwrap.TextWrapper(width=20)

    assert wrapper.wrap("a" + character + "b") == ["a b"]


def test_nonbreaking_space_is_not_recognized_as_whitespace():
    wrapper = subject_textwrap.TextWrapper(width=20)

    assert wrapper.wrap("a\u00a0b") == ["a\u00a0b"]


def test_break_long_words():
    wrapper = subject_textwrap.TextWrapper(
        width=3,
        break_long_words=True,
    )

    assert wrapper.wrap("abcdefgh") == [
        "abc",
        "def",
        "gh",
    ]


def test_do_not_break_long_words():
    wrapper = subject_textwrap.TextWrapper(
        width=3,
        break_long_words=False,
    )

    assert wrapper.wrap("abc defgh xy") == [
        "abc",
        "defgh",
        "xy",
    ]


def test_long_word_with_initial_indent():
    wrapper = subject_textwrap.TextWrapper(
        width=5,
        initial_indent=">>",
    )

    assert wrapper.wrap("abcdef") == [
        ">>abc",
        "def",
    ]


def test_width_smaller_than_indent_still_makes_progress():
    wrapper = subject_textwrap.TextWrapper(
        width=2,
        initial_indent=">>>",
        subsequent_indent=">>>",
    )

    assert wrapper.wrap("abc") == [
        ">>>a",
        ">>>b",
        ">>>c",
    ]


def test_break_on_hyphens():
    wrapper = subject_textwrap.TextWrapper(
        width=6,
        break_on_hyphens=True,
    )

    assert wrapper.wrap("alpha-beta") == [
        "alpha-",
        "beta",
    ]


def test_break_on_hyphens_false():
    wrapper = subject_textwrap.TextWrapper(
        width=6,
        break_on_hyphens=False,
    )

    assert wrapper.wrap("alpha-beta") == [
        "alpha-",
        "beta",
    ]


def test_hyphenated_word_prefers_hyphen_break():
    wrapper = subject_textwrap.TextWrapper(width=8)

    assert wrapper.wrap("abc-defghi") == [
        "abc-",
        "defghi",
    ]


def test_drop_whitespace_true():
    wrapper = subject_textwrap.TextWrapper(
        width=5,
        drop_whitespace=True,
    )

    assert wrapper.wrap("  abc   def  ") == [
        "  abc",
        "def",
    ]


def test_drop_whitespace_false():
    wrapper = subject_textwrap.TextWrapper(
        width=5,
        drop_whitespace=False,
    )

    assert wrapper.wrap("abc   def") == [
        "abc  ",
        " def",
    ]


def test_fix_sentence_endings():
    wrapper = subject_textwrap.TextWrapper(
        width=20,
        fix_sentence_endings=True,
    )

    assert wrapper.wrap("Hello. World.") == [
        "Hello.  World.",
    ]


def test_fix_sentence_endings_disabled():
    wrapper = subject_textwrap.TextWrapper(
        width=20,
        fix_sentence_endings=False,
    )

    assert wrapper.wrap("Hello. World.") == [
        "Hello. World.",
    ]


def test_fix_sentence_endings_requires_lowercase_letter_before_punctuation():
    wrapper = subject_textwrap.TextWrapper(
        width=30,
        fix_sentence_endings=True,
    )

    assert wrapper.wrap("HELLO. World! A. Test?") == [
        "HELLO. World! A. Test?",
    ]


def test_max_lines_truncates_with_placeholder():
    wrapper = subject_textwrap.TextWrapper(
        width=10,
        max_lines=2,
    )

    assert wrapper.wrap("one two three four five six") == [
        "one two",
        "three [...]",
    ]


def test_max_lines_one():
    wrapper = subject_textwrap.TextWrapper(
        width=12,
        max_lines=1,
    )

    assert wrapper.wrap("one two three four") == [
        "one [...]",
    ]


def test_custom_placeholder():
    wrapper = subject_textwrap.TextWrapper(
        width=10,
        max_lines=2,
        placeholder="...",
    )

    assert wrapper.wrap("one two three four five") == [
        "one two",
        "three...",
    ]


def test_placeholder_larger_than_width_raises():
    wrapper = subject_textwrap.TextWrapper(
        width=5,
        max_lines=1,
        placeholder="123456",
    )

    with pytest.raises(ValueError, match="placeholder too large"):
        wrapper.wrap("some text")


def test_placeholder_validation_accounts_for_indent():
    wrapper = subject_textwrap.TextWrapper(
        width=5,
        initial_indent=">>",
        max_lines=1,
        placeholder="1234",
    )

    with pytest.raises(ValueError, match="placeholder too large"):
        wrapper.wrap("some text")


@pytest.mark.parametrize("width", [0, -1, -10])
def test_nonpositive_width_raises(width):
    wrapper = subject_textwrap.TextWrapper(width=width)

    with pytest.raises(ValueError, match="invalid width"):
        wrapper.wrap("hello")


def test_invalid_width_is_checked_even_for_empty_text():
    wrapper = subject_textwrap.TextWrapper(width=0)

    with pytest.raises(ValueError, match="invalid width"):
        wrapper.wrap("")


def test_textwrapper_fill_matches_wrap():
    wrapper = subject_textwrap.TextWrapper(width=8)
    text = "one two three four"

    assert wrapper.fill(text) == "\n".join(wrapper.wrap(text))


def test_split_chunks():
    wrapper = subject_textwrap.TextWrapper()

    assert wrapper._split_chunks("hello world") == [
        "hello",
        " ",
        "world",
    ]


def test_munge_whitespace():
    wrapper = subject_textwrap.TextWrapper()

    assert wrapper._munge_whitespace(" foo\tbar\n\nbaz") == (
        " foo    bar  baz"
    )


def test_split_with_hyphens():
    wrapper = subject_textwrap.TextWrapper(break_on_hyphens=True)

    assert wrapper._split("goof-ball") == [
        "goof-",
        "ball",
    ]


def test_split_without_hyphens():
    wrapper = subject_textwrap.TextWrapper(break_on_hyphens=False)

    assert wrapper._split("goof-ball") == [
        "goof-ball",
    ]


def test_fix_sentence_endings_private_method():
    wrapper = subject_textwrap.TextWrapper(
        fix_sentence_endings=True,
    )
    chunks = ["Hello.", " ", "World", " ", "Done!"]

    wrapper._fix_sentence_endings(chunks)

    assert chunks == [
        "Hello.",
        "  ",
        "World",
        " ",
        "Done!",
    ]


def test_shorten_collapses_whitespace():
    assert subject_textwrap.shorten(
        "  Hello   world!  ",
        width=20,
    ) == "Hello world!"


def test_shorten_text_that_fits():
    assert subject_textwrap.shorten(
        "Hello world!",
        width=12,
    ) == "Hello world!"


def test_shorten_truncates_text():
    assert subject_textwrap.shorten(
        "Hello  world!",
        width=11,
    ) == "Hello [...]"


def test_shorten_at_exact_width():
    assert subject_textwrap.shorten(
        "Hello world!",
        width=12,
    ) == "Hello world!"


def test_shorten_custom_placeholder():
    assert subject_textwrap.shorten(
        "one two three",
        width=9,
        placeholder="...",
    ) == "one two..."


def test_shorten_empty_text():
    assert subject_textwrap.shorten("", width=10) == ""


def test_shorten_nonpositive_width_raises():
    with pytest.raises(ValueError, match="invalid width"):
        subject_textwrap.shorten("hello", width=0)


def test_dedent_removes_common_spaces():
    text = "    one\n    two\n    three"

    assert subject_textwrap.dedent(text) == (
        "one\ntwo\nthree"
    )


def test_dedent_removes_common_tabs():
    text = "\tone\n\ttwo\n\tthree"

    assert subject_textwrap.dedent(text) == (
        "one\ntwo\nthree"
    )


def test_dedent_handles_mixed_indentation():
    text = "  one\n    two\n  three"

    assert subject_textwrap.dedent(text) == (
        "one\n  two\nthree"
    )


def test_dedent_preserves_text_without_common_indentation():
    text = "  one\n\ttwo"

    assert subject_textwrap.dedent(text) == text


def test_dedent_normalizes_blank_lines():
    text = "    one\n    \n      \n    two\n"

    assert subject_textwrap.dedent(text) == (
        "one\n\n\ntwo\n"
    )


def test_dedent_empty_string():
    assert subject_textwrap.dedent("") == ""


def test_dedent_whitespace_only_string():
    assert subject_textwrap.dedent("   \t  ") == "   \t  "


def test_dedent_preserves_trailing_newline():
    assert subject_textwrap.dedent(
        "    one\n    two\n"
    ) == "one\ntwo\n"


def test_indent_adds_prefix_to_nonempty_lines():
    assert subject_textwrap.indent(
        "one\ntwo\nthree",
        "> ",
    ) == "> one\n> two\n> three"


def test_indent_does_not_prefix_empty_lines_by_default():
    assert subject_textwrap.indent(
        "one\n\n two\n",
        "> ",
    ) == "> one\n\n>  two\n"


def test_indent_does_not_prefix_whitespace_only_lines():
    assert subject_textwrap.indent(
        "one\n   \n\ttwo",
        "> ",
    ) == "> one\n   \n> \ttwo"


def test_indent_empty_string():
    assert subject_textwrap.indent("", "> ") == ""


def test_indent_custom_predicate():
    result = subject_textwrap.indent(
        "one\ntwo\nthree\n",
        "> ",
        predicate=lambda line: line.startswith(("t", "o")),
    )

    assert result == "> one\n> two\n> three\n"


def test_indent_predicate_can_select_no_lines():
    assert subject_textwrap.indent(
        "one\ntwo",
        "> ",
        predicate=lambda line: False,
    ) == "one\ntwo"


def test_indent_predicate_can_select_all_lines():
    assert subject_textwrap.indent(
        "one\n\ntwo",
        "> ",
        predicate=lambda line: True,
    ) == "> one\n> \n> two"


def test_indent_preserves_line_endings():
    assert subject_textwrap.indent(
        "one\r\ntwo\nthree\r",
        "> ",
    ) == "> one\r\n> two\n> three\r"


def test_public_exports():
    assert subject_textwrap.__all__ == [
        "TextWrapper",
        "wrap",
        "fill",
        "dedent",
        "indent",
        "shorten",
    ]