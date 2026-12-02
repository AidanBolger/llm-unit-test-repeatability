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
    assert subject_textwrap.wrap("hello world", width=5) == [
        "hello",
        "world",
    ]


def test_wrap_empty_and_whitespace():
    assert subject_textwrap.wrap("", width=10) == []
    assert subject_textwrap.wrap("   ", width=10) == []
    assert subject_textwrap.wrap("  hello  ", width=10) == ["hello"]


def test_wrap_collapses_whitespace():
    assert subject_textwrap.wrap("hello\tworld\nagain", width=20) == [
        "hello world again"
    ]


def test_wrap_expands_tabs():
    assert subject_textwrap.wrap("a\tb", width=20) == ["a       b"]


def test_wrap_custom_tabsize():
    assert subject_textwrap.wrap("a\tb", width=20, tabsize=4) == ["a   b"]


def test_wrap_without_tab_expansion():
    assert subject_textwrap.wrap(
        "a\tb", width=20, expand_tabs=False
    ) == ["a b"]


def test_wrap_without_whitespace_replacement():
    result = subject_textwrap.wrap(
        "a\tb", width=20, expand_tabs=False,
        replace_whitespace=False
    )
    assert result == ["a\tb"]


def test_wrap_breaks_long_words():
    assert subject_textwrap.wrap("abcdefgh", width=3) == [
        "abc",
        "def",
        "gh",
    ]


def test_wrap_preserves_long_words_when_breaking_disabled():
    assert subject_textwrap.wrap(
        "abc defgh ij", width=3, break_long_words=False
    ) == ["abc", "defgh", "ij"]


def test_wrap_with_initial_and_subsequent_indent():
    assert subject_textwrap.wrap(
        "one two three four",
        width=10,
        initial_indent="> ",
        subsequent_indent="  ",
    ) == ["> one two", "  three", "  four"]


def test_wrap_indent_counts_toward_width():
    result = subject_textwrap.wrap(
        "hello world",
        width=8,
        initial_indent=">>",
        subsequent_indent=">>",
    )
    assert result == [">> hello", ">> world"]
    assert all(len(line) <= 8 for line in result)


def test_wrap_without_dropping_whitespace():
    result = subject_textwrap.wrap(
        "one two three",
        width=7,
        drop_whitespace=False,
    )
    assert result == ["one ", "two ", "three"]


def test_wrap_break_on_hyphens():
    result = subject_textwrap.wrap(
        "hello-world", width=7, break_on_hyphens=True
    )
    assert result == ["hello-", "world"]


def test_wrap_without_break_on_hyphens():
    result = subject_textwrap.wrap(
        "hello-world", width=7, break_on_hyphens=False
    )
    assert result == ["hello-w", "orld"]


def test_wrap_hyphenated_long_word():
    result = subject_textwrap.wrap(
        "abcdefgh-ijklmnop",
        width=10,
        break_on_hyphens=True,
    )
    assert result == ["abcdefgh-", "ijklmnop"]


def test_wrap_fix_sentence_endings():
    result = subject_textwrap.wrap(
        "Hello. World! Next?",
        width=50,
        fix_sentence_endings=True,
    )
    assert result == ["Hello.  World!  Next?"]


def test_wrap_sentence_endings_disabled():
    result = subject_textwrap.wrap(
        "Hello. World!",
        width=50,
        fix_sentence_endings=False,
    )
    assert result == ["Hello. World!"]


def test_fill_matches_wrap():
    text = "one two three four five"
    expected = subject_textwrap.wrap(text, width=8)
    assert subject_textwrap.fill(text, width=8) == "\n".join(expected)


def test_textwrapper_fill():
    wrapper = subject_textwrap.TextWrapper(width=6)
    assert wrapper.fill("one two three") == "one\ntwo\nthree"


def test_textwrapper_wrap_and_fill_are_consistent():
    wrapper = subject_textwrap.TextWrapper(width=8)
    text = "alpha beta gamma"
    assert wrapper.fill(text) == "\n".join(wrapper.wrap(text))


@pytest.mark.parametrize("width", [0, -1, -10])
def test_wrap_rejects_nonpositive_width(width):
    with pytest.raises(ValueError, match="invalid width"):
        subject_textwrap.wrap("hello world", width=width)


def test_textwrapper_rejects_nonpositive_width():
    wrapper = subject_textwrap.TextWrapper(width=0)
    with pytest.raises(ValueError, match="invalid width"):
        wrapper.wrap("hello")


def test_max_lines_truncates_text():
    result = subject_textwrap.wrap(
        "one two three four five",
        width=10,
        max_lines=2,
    )
    assert len(result) == 2
    assert result[-1].endswith(" [...]")
    assert all(len(line) <= 10 for line in result)


def test_max_lines_one():
    result = subject_textwrap.wrap(
        "one two three four",
        width=12,
        max_lines=1,
    )
    assert result == ["one two [...]"]


def test_max_lines_none_does_not_truncate():
    result = subject_textwrap.wrap(
        "one two three four",
        width=8,
        max_lines=None,
    )
    assert result == ["one two", "three", "four"]


def test_max_lines_custom_placeholder():
    result = subject_textwrap.wrap(
        "one two three four",
        width=12,
        max_lines=1,
        placeholder="...",
    )
    assert result == ["one two..."]


def test_max_lines_placeholder_too_large():
    with pytest.raises(ValueError, match="placeholder too large"):
        subject_textwrap.wrap(
            "hello world",
            width=5,
            max_lines=1,
            placeholder=" very long",
        )


def test_max_lines_placeholder_with_indent_too_large():
    with pytest.raises(ValueError, match="placeholder too large"):
        subject_textwrap.wrap(
            "hello world",
            width=8,
            initial_indent=">>>",
            max_lines=1,
            placeholder=" [...]",
        )


def test_shorten_collapses_whitespace():
    assert subject_textwrap.shorten(
        "  hello   world \n again  ", width=30
    ) == "hello world again"


def test_shorten_returns_text_that_fits():
    assert subject_textwrap.shorten(
        "Hello  world!", width=12
    ) == "Hello world!"


def test_shorten_truncates_at_word_boundary():
    assert subject_textwrap.shorten(
        "Hello  world!", width=11
    ) == "Hello [...]"


def test_shorten_exact_width():
    assert subject_textwrap.shorten("hello world", width=11) == "hello world"


def test_shorten_custom_placeholder():
    assert subject_textwrap.shorten(
        "one two three", width=9, placeholder="..."
    ) == "one two..."


def test_shorten_empty_text():
    assert subject_textwrap.shorten("", width=10) == ""


def test_shorten_rejects_nonpositive_width():
    with pytest.raises(ValueError, match="invalid width"):
        subject_textwrap.shorten("hello", width=0)


def test_dedent_basic():
    text = "    hello\n    world\n"
    assert subject_textwrap.dedent(text) == "hello\nworld\n"


def test_dedent_different_indentation():
    text = "    hello\n      world\n    again"
    assert subject_textwrap.dedent(text) == "hello\n  world\nagain"


def test_dedent_blank_lines():
    text = "    hello\n\n      world\n    \n"
    assert subject_textwrap.dedent(text) == "hello\n\n  world\n\n"


def test_dedent_tabs():
    text = "\thello\n\tworld\n"
    assert subject_textwrap.dedent(text) == "hello\nworld\n"


def test_dedent_mixed_tabs_and_spaces():
    text = "  hello\n\tworld\n"
    assert subject_textwrap.dedent(text) == text


def test_dedent_removes_only_common_prefix():
    text = "    alpha\n  beta\n      gamma\n"
    assert subject_textwrap.dedent(text) == "  alpha\nbeta\n    gamma\n"


def test_dedent_empty_string():
    assert subject_textwrap.dedent("") == ""


def test_dedent_whitespace_only_lines():
    assert subject_textwrap.dedent("  \n\t\n") == "\n\n"


def test_indent_prefixes_nonempty_lines():
    text = "one\ntwo\nthree"
    assert subject_textwrap.indent(text, "> ") == (
        "> one\n> two\n> three"
    )


def test_indent_preserves_blank_lines():
    text = "one\n\ntwo\n"
    assert subject_textwrap.indent(text, "> ") == "> one\n\n> two\n"


def test_indent_does_not_prefix_whitespace_only_lines():
    text = "one\n   \ntwo\n\t\n"
    assert subject_textwrap.indent(text, "> ") == (
        "> one\n   \n> two\n\t\n"
    )


def test_indent_empty_text():
    assert subject_textwrap.indent("", "> ") == ""


def test_indent_custom_predicate():
    text = "one\ntwo\nthree\n"
    result = subject_textwrap.indent(
        text,
        "> ",
        predicate=lambda line: line.startswith("t"),
    )
    assert result == "one\n> two\n> three\n"


def test_indent_predicate_receives_complete_lines():
    received = []
    text = "alpha\nbeta\n"

    def predicate(line):
        received.append(line)
        return line.startswith("a")

    assert subject_textwrap.indent(text, "!", predicate) == (
        "!alpha\nbeta\n"
    )
    assert received == ["alpha\n", "beta\n"]


def test_indent_custom_prefix():
    assert subject_textwrap.indent("a\nb", "123") == "123a\n123b"


def test_indent_line_without_trailing_newline():
    assert subject_textwrap.indent("one\ntwo", "> ") == "> one\n> two"


def test_munge_whitespace():
    wrapper = subject_textwrap.TextWrapper()
    assert wrapper._munge_whitespace(" foo\tbar\n\nbaz") == (
        " foo    bar  baz"
    )


def test_munge_whitespace_without_expansion_or_replacement():
    wrapper = subject_textwrap.TextWrapper(
        expand_tabs=False,
        replace_whitespace=False,
    )
    assert wrapper._munge_whitespace("a\tb\nc") == "a\tb\nc"


def test_split_hyphenated_chunks():
    wrapper = subject_textwrap.TextWrapper()
    assert wrapper._split("Look, goof-ball -- use the -b option!") == [
        "Look,", " ", "goof-", "ball", " ", "--", " ",
        "use", " ", "the", " ", "-b", " ", "option!",
    ]


def test_split_without_hyphen_breaking():
    wrapper = subject_textwrap.TextWrapper(break_on_hyphens=False)
    assert wrapper._split("Look, goof-ball -- use the -b option!") == [
        "Look,", " ", "goof-ball", " ", "--", " ",
        "use", " ", "the", " ", "-b", " ", "option!",
    ]


def test_fix_sentence_endings_mutates_chunks():
    wrapper = subject_textwrap.TextWrapper(fix_sentence_endings=True)
    chunks = ["Hello.", " ", "World!", " ", "Next?"]
    wrapper._fix_sentence_endings(chunks)
    assert chunks == ["Hello.", "  ", "World!", "  ", "Next?"]


def test_fix_sentence_endings_requires_lowercase_letter():
    wrapper = subject_textwrap.TextWrapper(fix_sentence_endings=True)
    chunks = ["HELLO.", " ", "World."]
    wrapper._fix_sentence_endings(chunks)
    assert chunks == ["HELLO.", " ", "World."]


def test_wrap_preserves_nonbreaking_space():
    text = "hello\u00a0world"
    assert subject_textwrap.wrap(text, width=20) == [text]


def test_wrap_replaces_ascii_vertical_whitespace():
    text = "one\v two\f three\r\nfour"
    assert subject_textwrap.wrap(text, width=30) == [
        "one  two  three  four"
    ]


def test_all_public_names_are_exported():
    assert subject_textwrap.__all__ == [
        "TextWrapper",
        "wrap",
        "fill",
        "dedent",
        "indent",
        "shorten",
    ]