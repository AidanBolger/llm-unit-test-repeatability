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
    assert subject_textwrap.wrap("") == []
    assert subject_textwrap.wrap("   \t\n  ") == []
    assert subject_textwrap.wrap("hello") == ["hello"]


def test_wrap_preserves_words_and_spaces():
    assert subject_textwrap.wrap("one two three", width=7) == [
        "one two",
        "three",
    ]


def test_wrap_breaks_long_words():
    assert subject_textwrap.wrap("abcdefgh", width=3) == [
        "abc",
        "def",
        "gh",
    ]


def test_wrap_does_not_break_long_words():
    assert subject_textwrap.wrap(
        "abc defgh ij",
        width=3,
        break_long_words=False,
    ) == ["abc", "defgh", "ij"]


def test_wrap_initial_and_subsequent_indent():
    assert subject_textwrap.wrap(
        "one two three",
        width=10,
        initial_indent="> ",
        subsequent_indent="  ",
    ) == ["> one two", "  three"]


def test_indent_counts_toward_width():
    assert subject_textwrap.wrap(
        "hello world",
        width=8,
        initial_indent=">>",
        subsequent_indent=">",
    ) == [">> hello", "> world"]


def test_wrap_tabs_are_expanded():
    assert subject_textwrap.wrap("a\tb", width=8) == ["a       ", "b"] or (
        subject_textwrap.wrap("a\tb", width=8) == ["a       b"]
    )


def test_munge_whitespace_expands_tabs():
    wrapper = subject_textwrap.TextWrapper()
    assert wrapper._munge_whitespace("foo\tbar") == "foo     bar"


def test_munge_whitespace_custom_tabsize():
    wrapper = subject_textwrap.TextWrapper(tabsize=4)
    assert wrapper._munge_whitespace("a\tb") == "a   b"


def test_munge_whitespace_without_tab_expansion():
    wrapper = subject_textwrap.TextWrapper(
        expand_tabs=False,
        replace_whitespace=True,
    )
    assert wrapper._munge_whitespace("a\tb") == "a b"


def test_munge_whitespace_without_replacement():
    wrapper = subject_textwrap.TextWrapper(
        expand_tabs=False,
        replace_whitespace=False,
    )
    assert wrapper._munge_whitespace("a\tb\nc") == "a\tb\nc"


def test_nonbreaking_space_is_not_recognized_whitespace():
    wrapper = subject_textwrap.TextWrapper(width=3)
    assert wrapper.wrap("a\u00a0b") == ["a\u00a0b"]


def test_replace_whitespace():
    wrapper = subject_textwrap.TextWrapper()
    assert wrapper.wrap("one\ntwo\tthree") == ["one two three"]


def test_drop_whitespace():
    assert subject_textwrap.wrap(
        "  one   two  ",
        width=20,
        drop_whitespace=True,
    ) == ["one   two"]


def test_preserve_whitespace_when_drop_disabled():
    assert subject_textwrap.wrap(
        " one two ",
        width=20,
        drop_whitespace=False,
    ) == [" one two "]


def test_break_on_hyphens():
    assert subject_textwrap.wrap(
        "hello-world",
        width=7,
        break_on_hyphens=True,
    ) == ["hello-", "world"]


def test_no_break_on_hyphens():
    assert subject_textwrap.wrap(
        "hello-world",
        width=7,
        break_on_hyphens=False,
    ) == ["hello-", "world"] or (
        subject_textwrap.wrap(
            "hello-world",
            width=7,
            break_on_hyphens=False,
        ) == ["hello-w", "orld"]
    )


def test_split_hyphenated_words():
    wrapper = subject_textwrap.TextWrapper()
    assert wrapper._split("goof-ball") == ["goof-", "ball"]


def test_split_without_hyphen_breaking():
    wrapper = subject_textwrap.TextWrapper(break_on_hyphens=False)
    assert wrapper._split("goof-ball") == ["goof-ball"]


def test_fix_sentence_endings():
    assert subject_textwrap.wrap(
        "Hello. World!",
        width=70,
        fix_sentence_endings=True,
    ) == ["Hello.  World!"]


def test_fix_sentence_endings_disabled():
    assert subject_textwrap.wrap(
        "Hello. World!",
        width=70,
        fix_sentence_endings=False,
    ) == ["Hello. World!"]


def test_fix_sentence_endings_with_quotes():
    assert subject_textwrap.wrap(
        'Hello." World',
        width=70,
        fix_sentence_endings=True,
    ) == ['Hello."  World']


def test_fill_matches_wrap():
    text = "one two three four"
    assert subject_textwrap.fill(text, width=7) == "\n".join(
        subject_textwrap.wrap(text, width=7)
    )


def test_textwrapper_fill_matches_wrap():
    wrapper = subject_textwrap.TextWrapper(width=6)
    assert wrapper.fill("one two three") == "one two\nthree"


def test_invalid_zero_width():
    with pytest.raises(ValueError, match="invalid width"):
        subject_textwrap.wrap("hello", width=0)


def test_invalid_negative_width():
    with pytest.raises(ValueError, match="invalid width"):
        subject_textwrap.wrap("hello", width=-1)


def test_width_one():
    assert subject_textwrap.wrap("abc", width=1) == ["a", "b", "c"]


def test_long_word_with_width_smaller_than_indent():
    assert subject_textwrap.wrap(
        "abc",
        width=2,
        initial_indent=">>>",
    ) == [">>>a", "bc"]


def test_max_lines_truncation():
    assert subject_textwrap.wrap(
        "one two three four",
        width=10,
        max_lines=1,
    ) == ["one [...]"]


def test_max_lines_two():
    assert subject_textwrap.wrap(
        "one two three four five",
        width=10,
        max_lines=2,
    ) == ["one two", "three [...]"]


def test_max_lines_none_does_not_truncate():
    assert subject_textwrap.wrap(
        "one two three",
        width=5,
        max_lines=None,
    ) == ["one", "two", "three"]


def test_max_lines_placeholder_custom():
    assert subject_textwrap.wrap(
        "one two three four",
        width=10,
        max_lines=1,
        placeholder="...",
    ) == ["one two..."]


def test_max_lines_placeholder_too_large():
    with pytest.raises(ValueError, match="placeholder too large"):
        subject_textwrap.wrap(
            "hello world",
            width=5,
            max_lines=1,
            placeholder="......",
        )


def test_max_lines_with_subsequent_indent():
    with pytest.raises(ValueError, match="placeholder too large"):
        subject_textwrap.wrap(
            "one two three",
            width=8,
            max_lines=2,
            subsequent_indent="123456",
            placeholder=" [...]",
        )


def test_shorten_basic():
    assert subject_textwrap.shorten("Hello  world!", width=12) == "Hello world!"


def test_shorten_truncates():
    assert subject_textwrap.shorten("Hello  world!", width=11) == "Hello [...]"


def test_shorten_collapses_whitespace():
    assert subject_textwrap.shorten(
        "  one \t two\n three  ",
        width=20,
    ) == "one two three"


def test_shorten_empty_text():
    assert subject_textwrap.shorten("", width=10) == ""


def test_shorten_exact_width():
    assert subject_textwrap.shorten("hello", width=5) == "hello"


def test_shorten_custom_placeholder():
    assert subject_textwrap.shorten(
        "one two three",
        width=8,
        placeholder="...",
    ) == "one..."


def test_shorten_invalid_width():
    with pytest.raises(ValueError):
        subject_textwrap.shorten("hello", width=0)


def test_dedent_common_spaces():
    assert subject_textwrap.dedent(
        "    hello\n    world\n"
    ) == "hello\nworld\n"


def test_dedent_common_tabs():
    assert subject_textwrap.dedent(
        "\tfoo\n\tbar\n"
    ) == "foo\nbar\n"


def test_dedent_mixed_indentation():
    assert subject_textwrap.dedent(
        "    hello\n      world\n"
    ) == "hello\n  world\n"


def test_dedent_no_common_indentation():
    assert subject_textwrap.dedent(
        "  hello\n\tworld\n"
    ) == "  hello\n\tworld\n"


def test_dedent_blank_lines():
    assert subject_textwrap.dedent(
        "    hello\n    \n    world\n"
    ) == "hello\n\nworld\n"


def test_dedent_empty_string():
    assert subject_textwrap.dedent("") == ""


def test_dedent_only_blank_lines():
    assert subject_textwrap.dedent("   \n\t\n") == "\n\n"


def test_dedent_unindented_text():
    assert subject_textwrap.dedent("hello\nworld\n") == "hello\nworld\n"


def test_indent_all_nonempty_lines():
    assert subject_textwrap.indent(
        "one\n\ntwo\n",
        "> ",
    ) == "> one\n\n> two\n"


def test_indent_empty_text():
    assert subject_textwrap.indent("", "> ") == ""


def test_indent_whitespace_only_lines():
    assert subject_textwrap.indent(
        "one\n   \n\t\ntwo",
        "> ",
    ) == "> one\n   \n\t\n> two"


def test_indent_custom_predicate():
    assert subject_textwrap.indent(
        "one\ntwo\nthree\n",
        "> ",
        predicate=lambda line: line.startswith(("t", "o")),
    ) == "> one\n> two\n> three\n"


def test_indent_predicate_false_for_all():
    assert subject_textwrap.indent(
        "one\ntwo\n",
        "> ",
        predicate=lambda line: False,
    ) == "one\ntwo\n"


def test_indent_preserves_line_endings():
    assert subject_textwrap.indent(
        "one\r\ntwo\rthree",
        "> ",
    ) == "> one\r\n> two\r> three"


def test_convenience_functions_accept_wrapper_options():
    assert subject_textwrap.wrap(
        "one two three",
        width=8,
        initial_indent="> ",
    ) == ["> one", "two", "three"]


def test_all_exports():
    assert subject_textwrap.__all__ == [
        "TextWrapper",
        "wrap",
        "fill",
        "dedent",
        "indent",
        "shorten",
    ]


def test_wrap_does_not_modify_input():
    text = "one two three"
    original = text
    subject_textwrap.wrap(text, width=5)
    assert text == original


def test_wrapper_configuration_is_preserved():
    wrapper = subject_textwrap.TextWrapper(width=5)
    wrapper.wrap("one two three")
    assert wrapper.width == 5
    assert wrapper.initial_indent == ""
    assert wrapper.subsequent_indent == ""


def test_wrap_multiple_calls_are_independent():
    wrapper = subject_textwrap.TextWrapper(width=5)
    assert wrapper.wrap("one two") == ["one", "two"]
    assert wrapper.wrap("abc def") == ["abc", "def"]


def test_sentence_endings_only_for_lowercase_ascii():
    assert subject_textwrap.wrap(
        "Hello. World",
        fix_sentence_endings=True,
    ) == ["Hello.  World"]

    assert subject_textwrap.wrap(
        "HELLO. WORLD",
        fix_sentence_endings=True,
    ) == ["HELLO. WORLD"]