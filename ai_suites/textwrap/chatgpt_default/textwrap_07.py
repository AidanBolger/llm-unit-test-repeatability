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


def test_textwrapper_custom_attributes():
    wrapper = subject_textwrap.TextWrapper(
        width=20,
        initial_indent="> ",
        subsequent_indent="  ",
        expand_tabs=False,
        replace_whitespace=False,
        fix_sentence_endings=True,
        break_long_words=False,
        drop_whitespace=False,
        break_on_hyphens=False,
        tabsize=4,
        max_lines=3,
        placeholder="...",
    )
    assert wrapper.width == 20
    assert wrapper.initial_indent == "> "
    assert wrapper.subsequent_indent == "  "
    assert wrapper.expand_tabs is False
    assert wrapper.replace_whitespace is False
    assert wrapper.fix_sentence_endings is True
    assert wrapper.break_long_words is False
    assert wrapper.drop_whitespace is False
    assert wrapper.break_on_hyphens is False
    assert wrapper.tabsize == 4
    assert wrapper.max_lines == 3
    assert wrapper.placeholder == "..."


def test_munge_whitespace_expands_tabs():
    wrapper = subject_textwrap.TextWrapper()
    assert wrapper._munge_whitespace("foo\tbar") == "foo     bar"


def test_munge_whitespace_replaces_newlines_and_control_whitespace():
    wrapper = subject_textwrap.TextWrapper()
    assert wrapper._munge_whitespace("a\nb\rc\td") == "a b c     d"


def test_munge_whitespace_without_tab_expansion():
    wrapper = subject_textwrap.TextWrapper(
        expand_tabs=False,
        replace_whitespace=True,
    )
    assert wrapper._munge_whitespace("a\tb\nc") == "a b c"


def test_munge_whitespace_preserves_whitespace_when_replacement_disabled():
    wrapper = subject_textwrap.TextWrapper(
        expand_tabs=False,
        replace_whitespace=False,
    )
    assert wrapper._munge_whitespace("a\tb\nc") == "a\tb\nc"


def test_munge_whitespace_custom_tabsize():
    wrapper = subject_textwrap.TextWrapper(tabsize=4)
    assert wrapper._munge_whitespace("a\tb") == "a   b"


def test_nonbreaking_space_is_not_replaced():
    wrapper = subject_textwrap.TextWrapper()
    assert wrapper._munge_whitespace("a\u00a0b") == "a\u00a0b"


def test_split_chunks_words_and_whitespace():
    wrapper = subject_textwrap.TextWrapper()
    assert wrapper._split_chunks("Hello there!") == [
        "Hello", " ", "there!"
    ]


def test_split_chunks_hyphenated_words():
    wrapper = subject_textwrap.TextWrapper()
    assert wrapper._split("goof-ball") == ["goof-", "ball"]


def test_split_chunks_without_hyphen_breaking():
    wrapper = subject_textwrap.TextWrapper(break_on_hyphens=False)
    assert wrapper._split("goof-ball") == ["goof-ball"]


def test_split_chunks_empty_input():
    wrapper = subject_textwrap.TextWrapper()
    assert wrapper._split_chunks("") == []


def test_fix_sentence_endings():
    wrapper = subject_textwrap.TextWrapper(fix_sentence_endings=True)
    chunks = ["Hello.", " ", "Next", " ", "sentence!"]
    wrapper._fix_sentence_endings(chunks)
    assert chunks == ["Hello.", "  ", "Next", " ", "sentence!"]


def test_fix_sentence_endings_with_quotes():
    wrapper = subject_textwrap.TextWrapper(fix_sentence_endings=True)
    chunks = ["hello!'", " ", "next"]
    wrapper._fix_sentence_endings(chunks)
    assert chunks == ["hello!'", "  ", "next"]


def test_fix_sentence_endings_does_not_change_uppercase_endings():
    wrapper = subject_textwrap.TextWrapper(fix_sentence_endings=True)
    chunks = ["Hello.", " ", "Next"]
    wrapper._fix_sentence_endings(chunks)
    assert chunks == ["Hello.", " ", "Next"]


def test_wrap_basic():
    assert subject_textwrap.wrap(
        "The quick brown fox jumps over the lazy dog", width=10
    ) == [
        "The quick",
        "brown fox",
        "jumps over",
        "the lazy",
        "dog",
    ]


def test_wrap_empty_input():
    assert subject_textwrap.wrap("") == []


def test_wrap_whitespace_only_input():
    assert subject_textwrap.wrap("   \t\n  ") == []


def test_wrap_collapses_whitespace():
    assert subject_textwrap.wrap("one\t two\nthree", width=20) == [
        "one two three"
    ]


def test_wrap_respects_initial_and_subsequent_indent():
    assert subject_textwrap.wrap(
        "one two three four",
        width=10,
        initial_indent="> ",
        subsequent_indent="  ",
    ) == ["> one two", "  three", "  four"]


def test_wrap_breaks_long_words():
    assert subject_textwrap.wrap("abcdefghij", width=4) == [
        "abcd",
        "efgh",
        "ij",
    ]


def test_wrap_preserves_long_words_when_breaking_disabled():
    assert subject_textwrap.wrap(
        "abcdefghij", width=4, break_long_words=False
    ) == ["abcdefghij"]


def test_wrap_long_word_after_short_word():
    assert subject_textwrap.wrap(
        "a abcdefgh", width=4, break_long_words=False
    ) == ["a", "abcdefgh"]


def test_wrap_breaks_long_words_at_hyphens():
    assert subject_textwrap.wrap("abc-defgh", width=5) == [
        "abc-",
        "defgh",
    ]


def test_wrap_without_hyphen_breaking():
    assert subject_textwrap.wrap(
        "abc-defgh", width=5, break_on_hyphens=False
    ) == ["abc-d", "efgh"]


def test_wrap_preserves_whitespace_when_drop_disabled():
    assert subject_textwrap.wrap(
        "  one  two  ",
        width=20,
        drop_whitespace=False,
    ) == ["  one  two  "]


def test_wrap_drops_whitespace_at_line_boundaries():
    result = subject_textwrap.wrap("one   two", width=5)
    assert result == ["one", "two"]


def test_wrap_does_not_break_words_when_width_is_exceeded_by_indent():
    assert subject_textwrap.wrap(
        "abc", width=2, initial_indent=">>>"
    ) == [">>>a", "bc"]


@pytest.mark.parametrize("width", [0, -1, -10])
def test_wrap_rejects_nonpositive_width(width):
    with pytest.raises(ValueError, match="invalid width"):
        subject_textwrap.wrap("hello", width=width)


def test_wrap_with_sentence_endings():
    assert subject_textwrap.wrap(
        "hello. world", width=20, fix_sentence_endings=True
    ) == ["hello.  world"]


def test_fill_joins_wrapped_lines():
    assert subject_textwrap.fill(
        "one two three four", width=7
    ) == "one two\nthree\nfour"


def test_textwrapper_fill_matches_wrap():
    wrapper = subject_textwrap.TextWrapper(width=8)
    text = "one two three four"
    assert wrapper.fill(text) == "\n".join(wrapper.wrap(text))


def test_convenience_fill_matches_convenience_wrap():
    text = "one two three four"
    assert subject_textwrap.fill(text, width=8) == "\n".join(
        subject_textwrap.wrap(text, width=8)
    )


def test_shorten_collapses_whitespace():
    assert subject_textwrap.shorten(
        "  Hello   world!  ", width=20
    ) == "Hello world!"


def test_shorten_fits_exactly():
    assert subject_textwrap.shorten(
        "Hello world!", width=12
    ) == "Hello world!"


def test_shorten_truncates_with_default_placeholder():
    assert subject_textwrap.shorten(
        "Hello world!", width=11
    ) == "Hello [...]"


def test_shorten_with_custom_placeholder():
    assert subject_textwrap.shorten(
        "one two three",
        width=8,
        placeholder="...",
    ) == "one..."


def test_shorten_empty_text():
    assert subject_textwrap.shorten("", width=10) == ""


def test_shorten_single_word_too_long():
    assert subject_textwrap.shorten(
        "abcdefgh", width=5
    ) == "[...]"


def test_shorten_rejects_nonpositive_width():
    with pytest.raises(ValueError, match="invalid width"):
        subject_textwrap.shorten("hello", width=0)


def test_max_lines_truncates_text():
    wrapper = subject_textwrap.TextWrapper(width=8, max_lines=2)
    assert wrapper.wrap("one two three four five") == [
        "one two",
        "three [...]",
    ]


def test_max_lines_one_line():
    wrapper = subject_textwrap.TextWrapper(width=15, max_lines=1)
    assert wrapper.wrap("one two three four") == ["one two [...]"]


def test_max_lines_with_custom_placeholder():
    wrapper = subject_textwrap.TextWrapper(
        width=10,
        max_lines=2,
        placeholder="...",
    )
    assert wrapper.wrap("one two three four") == ["one two", "three..."]


def test_max_lines_rejects_placeholder_too_large():
    wrapper = subject_textwrap.TextWrapper(
        width=5,
        max_lines=1,
        placeholder="     x",
    )
    with pytest.raises(ValueError, match="placeholder too large"):
        wrapper.wrap("hello")


def test_max_lines_respects_subsequent_indent():
    wrapper = subject_textwrap.TextWrapper(
        width=12,
        initial_indent="",
        subsequent_indent=">> ",
        max_lines=2,
        placeholder="...",
    )
    assert wrapper.wrap("one two three four five") == [
        "one two",
        ">> three...",
    ]


def test_dedent_removes_common_indentation():
    assert subject_textwrap.dedent(
        "    one\n    two\n    three"
    ) == "one\ntwo\nthree"


def test_dedent_preserves_relative_indentation():
    assert subject_textwrap.dedent(
        "    one\n      two\n    three"
    ) == "one\n  two\nthree"


def test_dedent_handles_tabs():
    assert subject_textwrap.dedent(
        "\tone\n\ttwo\n"
    ) == "one\ntwo\n"


def test_dedent_does_not_treat_tabs_and_spaces_as_equal():
    assert subject_textwrap.dedent(
        "  hello\n\tworld"
    ) == "  hello\n\tworld"


def test_dedent_normalizes_blank_lines():
    assert subject_textwrap.dedent(
        "    one\n    \n    two\n\t\n"
    ) == "one\n\ntwo\n\n"


def test_dedent_empty_input():
    assert subject_textwrap.dedent("") == ""


def test_dedent_whitespace_only_input():
    assert subject_textwrap.dedent("   \n\t\n  ") == "\n\n"


def test_dedent_without_common_indentation():
    assert subject_textwrap.dedent("one\n  two\nthree") == (
        "one\n  two\nthree"
    )


def test_dedent_mixed_indentation():
    assert subject_textwrap.dedent(
        "  one\n    two\n three"
    ) == " one\n   two\nt hree"


def test_indent_prefixes_nonempty_lines():
    assert subject_textwrap.indent(
        "one\ntwo\nthree", "> "
    ) == "> one\n> two\n> three"


def test_indent_does_not_prefix_empty_lines_by_default():
    assert subject_textwrap.indent(
        "one\n\nthree\n", "> "
    ) == "> one\n\n> three\n"


def test_indent_does_not_prefix_whitespace_only_lines():
    assert subject_textwrap.indent(
        "one\n   \n\t\ntwo", "> "
    ) == "> one\n   \n\t\n> two"


def test_indent_empty_text():
    assert subject_textwrap.indent("", "> ") == ""


def test_indent_custom_predicate():
    assert subject_textwrap.indent(
        "one\ntwo\nthree",
        "> ",
        predicate=lambda line: line.startswith(("o", "t")),
    ) == "> one\n> two\n> three"


def test_indent_custom_predicate_selects_specific_lines():
    assert subject_textwrap.indent(
        "one\ntwo\nthree",
        "> ",
        predicate=lambda line: line.startswith("t"),
    ) == "one\n> two\n> three"


def test_indent_prefixes_blank_lines_when_predicate_returns_true():
    assert subject_textwrap.indent(
        "one\n\ntwo",
        "> ",
        predicate=lambda line: True,
    ) == "> one\n> \n> two"


def test_indent_preserves_line_endings():
    assert subject_textwrap.indent(
        "one\r\ntwo\rthree\n",
        "> ",
    ) == "> one\r\n> two\r> three\n"


def test_indent_predicate_receives_original_line():
    received = []

    def predicate(line):
        received.append(line)
        return False

    result = subject_textwrap.indent("one\ntwo\n", ">", predicate)

    assert result == "one\ntwo\n"
    assert received == ["one\n", "two\n"]


def test_all_exports():
    assert subject_textwrap.__all__ == [
        "TextWrapper",
        "wrap",
        "fill",
        "dedent",
        "indent",
        "shorten",
    ]