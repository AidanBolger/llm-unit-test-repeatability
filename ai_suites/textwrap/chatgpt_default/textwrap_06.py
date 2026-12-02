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
    assert subject_textwrap.wrap("Hello world", width=5) == [
        "Hello",
        "world",
    ]


def test_wrap_empty_and_whitespace():
    assert subject_textwrap.wrap("") == []
    assert subject_textwrap.wrap("   \t\n  ") == []
    assert subject_textwrap.wrap("  hello   world  ", width=20) == [
        "hello   world"
    ]


def test_wrap_converts_whitespace():
    assert subject_textwrap.wrap("hello\nworld", width=20) == [
        "hello world"
    ]
    assert subject_textwrap.wrap("hello\r\nworld", width=20) == [
        "hello world"
    ]
    assert subject_textwrap.wrap("hello\vworld", width=20) == [
        "hello world"
    ]
    assert subject_textwrap.wrap("hello\fworld", width=20) == [
        "hello world"
    ]


def test_wrap_expands_tabs():
    assert subject_textwrap.wrap("a\tb", width=20) == [
        "a       b"
    ]


def test_wrap_custom_tabsize():
    assert subject_textwrap.wrap("a\tb", width=20, tabsize=4) == [
        "a   b"
    ]


def test_wrap_without_tab_expansion():
    assert subject_textwrap.wrap(
        "a\tb",
        width=20,
        expand_tabs=False,
        replace_whitespace=False,
    ) == ["a\tb"]


def test_wrap_without_whitespace_replacement():
    assert subject_textwrap.wrap(
        "a\tb",
        width=20,
        expand_tabs=False,
        replace_whitespace=False,
    ) == ["a\tb"]


def test_wrap_with_initial_and_subsequent_indent():
    assert subject_textwrap.wrap(
        "one two three four",
        width=10,
        initial_indent="> ",
        subsequent_indent="  ",
    ) == [
        "> one two",
        "  three",
        "  four",
    ]


def test_wrap_indent_counts_toward_width():
    assert subject_textwrap.wrap(
        "hello world",
        width=8,
        initial_indent=">>",
        subsequent_indent=">",
    ) == [
        ">>hello",
        ">world",
    ]


def test_wrap_long_words():
    assert subject_textwrap.wrap("abcdefgh", width=3) == [
        "abc",
        "def",
        "gh",
    ]


def test_wrap_long_words_disabled():
    assert subject_textwrap.wrap(
        "abcdefgh ij",
        width=3,
        break_long_words=False,
    ) == [
        "abcdefgh",
        "ij",
    ]


def test_wrap_long_word_with_indent_larger_than_width():
    assert subject_textwrap.wrap(
        "abc",
        width=2,
        initial_indent="long",
    ) == [
        "longa",
        "bc",
    ]


def test_wrap_hyphenated_words():
    assert subject_textwrap.wrap(
        "alpha-beta-gamma",
        width=7,
        break_on_hyphens=True,
    ) == [
        "alpha-",
        "beta-",
        "gamma",
    ]


def test_wrap_hyphenated_words_without_breaking_on_hyphens():
    assert subject_textwrap.wrap(
        "alpha-beta-gamma",
        width=7,
        break_on_hyphens=False,
    ) == [
        "alpha-b",
        "eta-gam",
        "ma",
    ]


def test_wrap_em_dash():
    assert subject_textwrap.wrap("hello--world", width=7) == [
        "hello--",
        "world",
    ]


def test_wrap_drop_whitespace_false():
    assert subject_textwrap.wrap(
        "one two three",
        width=5,
        drop_whitespace=False,
    ) == [
        "one ",
        "two ",
        "three",
    ]


def test_wrap_drop_whitespace_true():
    assert subject_textwrap.wrap(
        "one two three",
        width=5,
        drop_whitespace=True,
    ) == [
        "one",
        "two",
        "three",
    ]


def test_wrap_fix_sentence_endings():
    assert subject_textwrap.wrap(
        "Hello. World!",
        width=30,
        fix_sentence_endings=True,
    ) == ["Hello.  World!"]


def test_wrap_sentence_endings_default():
    assert subject_textwrap.wrap(
        "Hello. World!",
        width=30,
    ) == ["Hello. World!"]


def test_wrap_sentence_endings_only_lowercase_chunks():
    assert subject_textwrap.wrap(
        "hello. World",
        width=30,
        fix_sentence_endings=True,
    ) == ["hello.  World"]


def test_wrap_max_lines():
    assert subject_textwrap.wrap(
        "one two three four five",
        width=8,
        max_lines=2,
    ) == [
        "one two",
        "three [...]",
    ]


def test_wrap_max_lines_one():
    assert subject_textwrap.wrap(
        "one two three",
        width=8,
        max_lines=1,
    ) == ["one [...]"]


def test_wrap_max_lines_without_truncation():
    assert subject_textwrap.wrap(
        "one two",
        width=10,
        max_lines=2,
    ) == ["one two"]


def test_wrap_custom_placeholder():
    assert subject_textwrap.wrap(
        "one two three",
        width=10,
        max_lines=1,
        placeholder="...",
    ) == ["one two..."]


def test_wrap_max_lines_placeholder_validation():
    with pytest.raises(ValueError, match="placeholder too large"):
        subject_textwrap.wrap(
            "hello world",
            width=5,
            max_lines=1,
            placeholder="......",
        )


@pytest.mark.parametrize("width", [0, -1, -10])
def test_wrap_rejects_nonpositive_width(width):
    with pytest.raises(ValueError, match="invalid width"):
        subject_textwrap.wrap("hello world", width=width)


def test_textwrapper_wrap_and_fill():
    wrapper = subject_textwrap.TextWrapper(width=5)
    assert wrapper.wrap("hello world") == ["hello", "world"]
    assert wrapper.fill("hello world") == "hello\nworld"


def test_textwrapper_fill_empty():
    wrapper = subject_textwrap.TextWrapper(width=10)
    assert wrapper.fill("") == ""


def test_convenience_fill_matches_wrap():
    text = "one two three four"
    assert subject_textwrap.fill(text, width=8) == "\n".join(
        subject_textwrap.wrap(text, width=8)
    )


def test_shorten_collapses_whitespace():
    assert subject_textwrap.shorten(
        "  Hello   world!\n",
        width=20,
    ) == "Hello world!"


def test_shorten_exact_width():
    assert subject_textwrap.shorten(
        "Hello world!",
        width=12,
    ) == "Hello world!"


def test_shorten_truncates():
    assert subject_textwrap.shorten(
        "Hello  world!",
        width=11,
    ) == "Hello [...]"


def test_shorten_placeholder_customization():
    assert subject_textwrap.shorten(
        "one two three",
        width=9,
        placeholder="...",
    ) == "one two..."


def test_shorten_empty_text():
    assert subject_textwrap.shorten("", width=10) == ""


def test_shorten_width_too_small():
    with pytest.raises(ValueError, match="placeholder too large"):
        subject_textwrap.shorten("hello", width=3)


def test_dedent_basic():
    assert subject_textwrap.dedent(
        "    hello\n    world\n"
    ) == "hello\nworld\n"


def test_dedent_different_indentation():
    assert subject_textwrap.dedent(
        "    hello\n      world\n    again\n"
    ) == "hello\n  world\nagain\n"


def test_dedent_mixed_tabs_and_spaces():
    assert subject_textwrap.dedent(
        "  hello\n  world\n"
    ) == "hello\nworld\n"


def test_dedent_tabs_are_not_equal_to_spaces():
    text = "  hello\n\tworld\n"
    assert subject_textwrap.dedent(text) == text


def test_dedent_blank_lines():
    assert subject_textwrap.dedent(
        "    hello\n    \n    world\n"
    ) == "hello\n\nworld\n"


def test_dedent_all_blank_lines():
    assert subject_textwrap.dedent("   \n\t\n") == "\n\n"


def test_dedent_no_common_indentation():
    text = "hello\n world\n"
    assert subject_textwrap.dedent(text) == text


def test_dedent_empty_string():
    assert subject_textwrap.dedent("") == ""


def test_dedent_single_line():
    assert subject_textwrap.dedent("    hello") == "hello"


def test_indent_all_nonempty_lines():
    assert subject_textwrap.indent(
        "hello\nworld\n",
        "> ",
    ) == "> hello\n> world\n"


def test_indent_skips_empty_lines():
    assert subject_textwrap.indent(
        "hello\n\nworld\n",
        "> ",
    ) == "> hello\n\n> world\n"


def test_indent_skips_whitespace_only_lines():
    assert subject_textwrap.indent(
        "hello\n   \n\t\nworld\n",
        "> ",
    ) == "> hello\n   \n\t\n> world\n"


def test_indent_empty_text():
    assert subject_textwrap.indent("", "> ") == ""


def test_indent_without_trailing_newline():
    assert subject_textwrap.indent(
        "hello\nworld",
        "> ",
    ) == "> hello\n> world"


def test_indent_custom_predicate():
    assert subject_textwrap.indent(
        "hello\nworld\n123\n",
        "> ",
        predicate=lambda line: line.startswith("w") or line.startswith("1"),
    ) == "hello\n> world\n> 123\n"


def test_indent_predicate_receives_original_lines():
    seen = []

    def predicate(line):
        seen.append(line)
        return line.startswith("a")

    result = subject_textwrap.indent(
        "apple\nbanana\n",
        "*",
        predicate=predicate,
    )

    assert result == "*apple\nbanana\n"
    assert seen == ["apple\n", "banana\n"]


def test_indent_prefix_can_be_empty():
    assert subject_textwrap.indent("hello\nworld", "") == "hello\nworld"


def test_public_exports():
    assert subject_textwrap.__all__ == [
        "TextWrapper",
        "wrap",
        "fill",
        "dedent",
        "indent",
        "shorten",
    ]


def test_textwrapper_split_chunks():
    wrapper = subject_textwrap.TextWrapper()
    assert wrapper._split_chunks("hello world") == [
        "hello",
        " ",
        "world",
    ]


def test_textwrapper_munge_whitespace():
    wrapper = subject_textwrap.TextWrapper()
    assert wrapper._munge_whitespace(" foo\tbar\n\nbaz") == (
        " foo    bar  baz"
    )


def test_textwrapper_munge_whitespace_without_expansion():
    wrapper = subject_textwrap.TextWrapper(
        expand_tabs=False,
        replace_whitespace=True,
    )
    assert wrapper._munge_whitespace("a\tb\nc") == "a b c"


def test_textwrapper_split_without_hyphen_breaking():
    wrapper = subject_textwrap.TextWrapper(
        break_on_hyphens=False
    )
    assert wrapper._split("goof-ball test") == [
        "goof-ball",
        " ",
        "test",
    ]


def test_textwrapper_split_with_hyphen_breaking():
    wrapper = subject_textwrap.TextWrapper(
        break_on_hyphens=True
    )
    assert wrapper._split("goof-ball test") == [
        "goof-",
        "ball",
        " ",
        "test",
    ]


def test_textwrapper_fix_sentence_endings():
    wrapper = subject_textwrap.TextWrapper(
        fix_sentence_endings=True
    )
    chunks = ["hello.", " ", "world"]
    wrapper._fix_sentence_endings(chunks)
    assert chunks == ["hello.", "  ", "world"]


def test_textwrapper_fix_sentence_endings_quoted():
    wrapper = subject_textwrap.TextWrapper(
        fix_sentence_endings=True
    )
    chunks = ['hello."', " ", "world"]
    wrapper._fix_sentence_endings(chunks)
    assert chunks == ['hello."', "  ", "world"]


def test_textwrapper_fix_sentence_endings_does_not_change_non_endings():
    wrapper = subject_textwrap.TextWrapper(
        fix_sentence_endings=True
    )
    chunks = ["hello", " ", "world"]
    wrapper._fix_sentence_endings(chunks)
    assert chunks == ["hello", " ", "world"]


def test_textwrapper_wrap_preserves_nonbreaking_space():
    assert subject_textwrap.wrap(
        "hello\u00a0world",
        width=20,
    ) == ["hello\u00a0world"]


def test_wrap_preserves_whitespace_when_replacement_disabled():
    assert subject_textwrap.wrap(
        "a\nb",
        width=20,
        replace_whitespace=False,
    ) == ["a\nb"]