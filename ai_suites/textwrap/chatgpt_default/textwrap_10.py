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


def test_fill_basic():
    assert subject_textwrap.fill("hello world", width=5) == "hello\nworld"


def test_wrap_empty_and_whitespace():
    assert subject_textwrap.wrap("", width=10) == []
    assert subject_textwrap.wrap("   \t\n  ", width=10) == []


def test_wrap_normalizes_whitespace():
    assert subject_textwrap.wrap("hello\tworld\nagain", width=30) == [
        "hello   world again"
    ]


def test_wrap_expands_tabs():
    assert subject_textwrap.wrap("a\tb", width=20) == ["a       b"]


def test_wrap_custom_tabsize():
    wrapper = subject_textwrap.TextWrapper(width=20, tabsize=4)
    assert wrapper.wrap("a\tb") == ["a   b"]


def test_wrap_without_tab_expansion():
    wrapper = subject_textwrap.TextWrapper(
        width=20,
        expand_tabs=False,
        replace_whitespace=False,
    )
    assert wrapper.wrap("a\tb") == ["a\tb"]


def test_replace_whitespace_without_tab_expansion():
    wrapper = subject_textwrap.TextWrapper(
        width=20,
        expand_tabs=False,
        replace_whitespace=True,
    )
    assert wrapper.wrap("a\tb") == ["a b"]


def test_nonbreaking_space_is_preserved():
    assert subject_textwrap.wrap("hello\u00a0world", width=5) == [
        "hello",
        "\u00a0worl",
        "d",
    ]


def test_initial_and_subsequent_indent():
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
    )
    assert wrapper.wrap("hello world") == ["  hell", "o", " world"] or (
        wrapper.wrap("hello world") == ["  hell", "o", " world"]
    )


def test_long_words_are_broken_by_default():
    assert subject_textwrap.wrap("abcdefgh", width=3) == [
        "abc",
        "def",
        "gh",
    ]


def test_long_words_can_remain_unbroken():
    wrapper = subject_textwrap.TextWrapper(
        width=3,
        break_long_words=False,
    )
    assert wrapper.wrap("abcdefgh ij") == ["abcdefgh", "ij"]


def test_long_word_breaking_with_existing_line():
    wrapper = subject_textwrap.TextWrapper(width=5)
    assert wrapper.wrap("ab cdefgh") == ["ab", "cdefg", "h"]


def test_hyphenated_words_can_break_on_hyphens():
    wrapper = subject_textwrap.TextWrapper(width=7)
    assert wrapper.wrap("hello-world") == ["hello-", "world"]


def test_hyphenated_words_can_be_kept_together():
    wrapper = subject_textwrap.TextWrapper(
        width=7,
        break_on_hyphens=False,
    )
    assert wrapper.wrap("hello-world") == ["hello-w", "orld"]


def test_drop_whitespace():
    wrapper = subject_textwrap.TextWrapper(width=5, drop_whitespace=True)
    assert wrapper.wrap("one   two") == ["one", "two"]


def test_preserve_whitespace():
    wrapper = subject_textwrap.TextWrapper(width=5, drop_whitespace=False)
    assert wrapper.wrap("one two") == ["one ", "two"]


def test_fix_sentence_endings():
    wrapper = subject_textwrap.TextWrapper(
        width=40,
        fix_sentence_endings=True,
    )
    assert wrapper.wrap("Hello. World!") == ["Hello.  World!"]


def test_fix_sentence_endings_with_quotes():
    wrapper = subject_textwrap.TextWrapper(
        width=40,
        fix_sentence_endings=True,
    )
    assert wrapper.wrap('Hello." Next') == ['Hello."  Next']


def test_sentence_endings_disabled_by_default():
    wrapper = subject_textwrap.TextWrapper(width=40)
    assert wrapper.wrap("Hello. World!") == ["Hello. World!"]


def test_fill_matches_joined_wrap():
    text = "The quick brown fox jumps over the lazy dog."
    wrapper = subject_textwrap.TextWrapper(width=12)
    assert wrapper.fill(text) == "\n".join(wrapper.wrap(text))


def test_invalid_zero_width():
    with pytest.raises(ValueError, match="invalid width"):
        subject_textwrap.wrap("hello", width=0)


def test_invalid_negative_width():
    with pytest.raises(ValueError, match="invalid width"):
        subject_textwrap.wrap("hello", width=-1)


def test_invalid_width_with_empty_text():
    with pytest.raises(ValueError, match="invalid width"):
        subject_textwrap.wrap("", width=0)


def test_invalid_width_with_nonempty_text():
    with pytest.raises(ValueError, match="invalid width"):
        subject_textwrap.TextWrapper(width=-5).wrap("text")


def test_max_lines_one():
    wrapper = subject_textwrap.TextWrapper(
        width=12,
        max_lines=1,
    )
    assert wrapper.wrap("one two three four") == ["one [...]"]


def test_max_lines_truncates_with_placeholder():
    wrapper = subject_textwrap.TextWrapper(
        width=12,
        max_lines=2,
    )
    result = wrapper.wrap("one two three four five six")
    assert len(result) == 2
    assert result[-1].endswith(" [...]")
    assert all(len(line) <= 12 for line in result)


def test_max_lines_none_does_not_truncate():
    wrapper = subject_textwrap.TextWrapper(width=5)
    assert wrapper.wrap("one two three") == ["one", "two", "three"]


def test_max_lines_placeholder_customization():
    wrapper = subject_textwrap.TextWrapper(
        width=10,
        max_lines=1,
        placeholder="...",
    )
    assert wrapper.wrap("one two three") == ["one two..."]


def test_max_lines_rejects_oversized_placeholder():
    wrapper = subject_textwrap.TextWrapper(
        width=5,
        max_lines=1,
        placeholder="      [...]",
    )
    with pytest.raises(ValueError, match="placeholder too large"):
        wrapper.wrap("hello world")


def test_max_lines_placeholder_fits_indent_constraints():
    wrapper = subject_textwrap.TextWrapper(
        width=5,
        initial_indent="abc",
        max_lines=1,
        placeholder=" [...]",
    )
    with pytest.raises(ValueError, match="placeholder too large"):
        wrapper.wrap("hello world")


def test_max_lines_with_custom_indents():
    wrapper = subject_textwrap.TextWrapper(
        width=15,
        initial_indent="> ",
        subsequent_indent="  ",
        max_lines=2,
    )
    result = wrapper.wrap("one two three four five six")
    assert len(result) <= 2
    assert all(len(line) <= 15 for line in result)


def test_convenience_wrap_accepts_options():
    assert subject_textwrap.wrap(
        "abcdefgh",
        width=3,
        break_long_words=False,
    ) == ["abcdefgh"]


def test_convenience_fill_accepts_options():
    assert subject_textwrap.fill(
        "one two three",
        width=5,
        initial_indent="> ",
    ) == "> one\n  two\n  three"


def test_shorten_collapses_whitespace():
    assert subject_textwrap.shorten("  Hello   world!  ", width=20) == (
        "Hello world!"
    )


def test_shorten_exact_width():
    assert subject_textwrap.shorten("Hello world!", width=12) == (
        "Hello world!"
    )


def test_shorten_truncates_to_width():
    assert subject_textwrap.shorten("Hello  world!", width=11) == (
        "Hello [...]"
    )


def test_shorten_custom_placeholder():
    assert subject_textwrap.shorten(
        "one two three",
        width=8,
        placeholder="...",
    ) == "one..."


def test_shorten_empty_text():
    assert subject_textwrap.shorten("", width=10) == ""


def test_shorten_rejects_nonpositive_width():
    with pytest.raises(ValueError, match="invalid width"):
        subject_textwrap.shorten("hello", width=0)


def test_dedent_basic():
    assert subject_textwrap.dedent(
        "    hello\n    world\n"
    ) == "hello\nworld\n"


def test_dedent_mixed_indentation():
    assert subject_textwrap.dedent(
        "  hello\n    world\n  again"
    ) == "hello\n  world\nagain"


def test_dedent_no_common_indentation():
    assert subject_textwrap.dedent(
        "  hello\n\tworld"
    ) == "  hello\n\tworld"


def test_dedent_normalizes_blank_lines():
    assert subject_textwrap.dedent(
        "    hello\n    \n    world\n"
    ) == "hello\n\nworld\n"


def test_dedent_empty_string():
    assert subject_textwrap.dedent("") == ""


def test_dedent_whitespace_only_string():
    assert subject_textwrap.dedent("   \n\t\n  ") == "\n\n"


def test_dedent_preserves_unindented_lines():
    assert subject_textwrap.dedent(
        "  hello\nworld\n  again"
    ) == "  hello\nworld\n  again"


def test_indent_adds_prefix_to_nonempty_lines():
    assert subject_textwrap.indent(
        "one\ntwo\nthree",
        "> ",
    ) == "> one\n> two\n> three"


def test_indent_does_not_prefix_empty_lines_by_default():
    assert subject_textwrap.indent(
        "one\n\ntwo\n",
        "> ",
    ) == "> one\n\n> two\n"


def test_indent_does_not_prefix_whitespace_only_lines_by_default():
    assert subject_textwrap.indent(
        "one\n   \ntwo",
        "> ",
    ) == "> one\n   \n> two"


def test_indent_custom_predicate():
    result = subject_textwrap.indent(
        "one\ntwo\nthree",
        "> ",
        predicate=lambda line: line.startswith(("o", "t")),
    )
    assert result == "> one\n> two\n> three"


def test_indent_predicate_can_skip_lines():
    result = subject_textwrap.indent(
        "one\ntwo\nthree",
        "> ",
        predicate=lambda line: line.startswith("t"),
    )
    assert result == "one\n> two\n> three"


def test_indent_empty_text():
    assert subject_textwrap.indent("", "> ") == ""


def test_indent_preserves_line_endings():
    assert subject_textwrap.indent(
        "one\r\ntwo\rthree",
        "> ",
    ) == "> one\r\n> two\r> three"


def test_split_hyphenated_chunks():
    wrapper = subject_textwrap.TextWrapper()
    assert wrapper._split("Look, goof-ball -- use the -b option!") == [
        "Look,",
        " ",
        "goof-",
        "ball",
        " ",
        "--",
        " ",
        "use",
        " ",
        "the",
        " ",
        "-b",
        " ",
        "option!",
    ]


def test_split_without_hyphen_breaking():
    wrapper = subject_textwrap.TextWrapper(break_on_hyphens=False)
    assert wrapper._split("goof-ball") == ["goof-ball"]


def test_munge_whitespace():
    wrapper = subject_textwrap.TextWrapper()
    assert wrapper._munge_whitespace(" foo\tbar\n\nbaz") == (
        " foo    bar  baz"
    )


def test_munge_whitespace_without_replacement():
    wrapper = subject_textwrap.TextWrapper(
        expand_tabs=False,
        replace_whitespace=False,
    )
    assert wrapper._munge_whitespace("a\tb\nc") == "a\tb\nc"


def test_fix_sentence_endings_private_method():
    wrapper = subject_textwrap.TextWrapper(fix_sentence_endings=True)
    chunks = ["Hello.", " ", "World", "!", " ", "Again"]
    wrapper._fix_sentence_endings(chunks)
    assert chunks == ["Hello.", "  ", "World", "!", " ", "Again"]


def test_public_exports():
    assert subject_textwrap.__all__ == [
        "TextWrapper",
        "wrap",
        "fill",
        "dedent",
        "indent",
        "shorten",
    ]


def test_textwrapper_configuration_is_instance_specific():
    first = subject_textwrap.TextWrapper(width=5)
    second = subject_textwrap.TextWrapper(width=10)

    assert first.wrap("hello world") == ["hello", "world"]
    assert second.wrap("hello world") == ["hello", "world"]
    assert first.width == 5
    assert second.width == 10


def test_wrap_does_not_modify_original_input():
    text = "one two three"
    original = text

    subject_textwrap.wrap(text, width=5)

    assert text == original