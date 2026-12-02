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
    assert subject_textwrap.wrap("   ", width=10) == []


def test_fill_basic():
    assert subject_textwrap.fill("Hello world", width=20) == "Hello world"
    assert subject_textwrap.fill("Hello world", width=5) == "Hello\nworld"
    assert subject_textwrap.fill("", width=10) == ""


def test_wrap_converts_whitespace():
    assert subject_textwrap.wrap("hello\nworld", width=20) == [
        "hello world"
    ]
    assert subject_textwrap.wrap("hello\r\nworld", width=20) == [
        "hello world"
    ]
    assert subject_textwrap.wrap("hello\tworld", width=20) == [
        "hello   world"
    ]
    assert subject_textwrap.wrap("hello\vworld", width=20) == [
        "hello world"
    ]


def test_wrap_expand_tabs_disabled():
    assert subject_textwrap.wrap(
        "hello\tworld",
        width=20,
        expand_tabs=False
    ) == ["hello world"]


def test_wrap_replace_whitespace_disabled():
    assert subject_textwrap.wrap(
        "hello\nworld",
        width=20,
        replace_whitespace=False
    ) == ["hello\nworld"]


def test_munge_whitespace():
    wrapper = subject_textwrap.TextWrapper(tabsize=4)
    assert wrapper._munge_whitespace("a\tb\nc") == "a   b c"

    wrapper = subject_textwrap.TextWrapper(
        expand_tabs=False,
        replace_whitespace=False
    )
    assert wrapper._munge_whitespace("a\tb\nc") == "a\tb\nc"


def test_tabsize():
    wrapper = subject_textwrap.TextWrapper(tabsize=4)
    assert wrapper._munge_whitespace("a\tb") == "a   b"

    wrapper = subject_textwrap.TextWrapper(tabsize=1)
    assert wrapper._munge_whitespace("a\tb") == "a b"


def test_nonbreaking_space_is_preserved():
    assert subject_textwrap.wrap("hello\u00a0world", width=20) == [
        "hello\u00a0world"
    ]


def test_initial_and_subsequent_indent():
    assert subject_textwrap.wrap(
        "one two three four",
        width=10,
        initial_indent="> ",
        subsequent_indent="  "
    ) == ["> one two", "  three", "  four"]


def test_indent_counts_toward_width():
    assert subject_textwrap.wrap(
        "hello world",
        width=8,
        initial_indent=">>"
    ) == [">> hello", "world"]


def test_long_words_are_broken():
    assert subject_textwrap.wrap("abcdefgh", width=3) == [
        "abc", "def", "gh"
    ]


def test_long_words_can_remain_unbroken():
    assert subject_textwrap.wrap(
        "abcdefgh",
        width=3,
        break_long_words=False
    ) == ["abcdefgh"]


def test_long_word_after_short_word():
    assert subject_textwrap.wrap(
        "a abcdef",
        width=3,
        break_long_words=False
    ) == ["a", "abcdef"]


def test_break_on_hyphens():
    assert subject_textwrap.wrap(
        "foo-bar-baz",
        width=5,
        break_on_hyphens=True
    ) == ["foo-", "bar-", "baz"]

    assert subject_textwrap.wrap(
        "foo-bar-baz",
        width=5,
        break_on_hyphens=False
    ) == ["foo-b", "ar-ba", "z"]


def test_hyphenated_long_word_breaking():
    assert subject_textwrap.wrap(
        "alpha-beta",
        width=7
    ) == ["alpha-", "beta"]


def test_drop_whitespace():
    assert subject_textwrap.wrap(
        "one   two   three",
        width=6,
        drop_whitespace=True
    ) == ["one", "two", "three"]

    assert subject_textwrap.wrap(
        "one   two",
        width=6,
        drop_whitespace=False
    ) == ["one   ", "two"]


def test_sentence_endings():
    assert subject_textwrap.wrap(
        "Hello. World!",
        width=30,
        fix_sentence_endings=True
    ) == ["Hello.  World!"]

    assert subject_textwrap.wrap(
        "Hello. World!",
        width=30,
        fix_sentence_endings=False
    ) == ["Hello. World!"]


def test_sentence_endings_with_quotes():
    assert subject_textwrap.wrap(
        'Hello." World',
        width=30,
        fix_sentence_endings=True
    ) == ['Hello."  World']


def test_max_lines_truncation():
    assert subject_textwrap.wrap(
        "one two three four",
        width=8,
        max_lines=1
    ) == ["one [...]"]

    assert subject_textwrap.wrap(
        "one two three four",
        width=8,
        max_lines=2
    ) == ["one two", "three [...]"]


def test_max_lines_placeholder():
    assert subject_textwrap.wrap(
        "one two three",
        width=10,
        max_lines=1,
        placeholder="..."
    ) == ["one two..."]

    assert subject_textwrap.wrap(
        "one two three",
        width=10,
        max_lines=1,
        placeholder=" [more]"
    ) == ["one [more]"]


def test_max_lines_with_no_truncation():
    assert subject_textwrap.wrap(
        "one two",
        width=20,
        max_lines=1
    ) == ["one two"]


def test_max_lines_zero():
    assert subject_textwrap.wrap(
        "one two three",
        width=10,
        max_lines=0
    ) == ["one two", "three"]


@pytest.mark.parametrize("width", [0, -1, -10])
def test_invalid_width(width):
    with pytest.raises(ValueError, match="invalid width"):
        subject_textwrap.wrap("hello", width=width)


def test_placeholder_too_large():
    with pytest.raises(ValueError, match="placeholder too large"):
        subject_textwrap.wrap(
            "hello world",
            width=5,
            max_lines=1,
            placeholder=" [...]"
        )


def test_placeholder_validation_uses_relevant_indent():
    with pytest.raises(ValueError, match="placeholder too large"):
        subject_textwrap.wrap(
            "hello world",
            width=8,
            initial_indent=">>",
            max_lines=1,
            placeholder=" [...]"
        )


def test_fill_matches_wrap():
    text = "The quick brown fox jumps over the lazy dog."
    assert subject_textwrap.fill(text, width=12) == "\n".join(
        subject_textwrap.wrap(text, width=12)
    )


def test_shorten_collapses_whitespace():
    assert subject_textwrap.shorten(
        "Hello  world!",
        width=12
    ) == "Hello world!"

    assert subject_textwrap.shorten(
        "  Hello \n world!  ",
        width=12
    ) == "Hello world!"


def test_shorten_truncates():
    assert subject_textwrap.shorten(
        "Hello  world!",
        width=11
    ) == "Hello [...]"

    assert subject_textwrap.shorten(
        "one two three",
        width=8
    ) == "one [...]"


def test_shorten_custom_placeholder():
    assert subject_textwrap.shorten(
        "one two three",
        width=9,
        placeholder="..."
    ) == "one two..."


def test_shorten_exact_width():
    assert subject_textwrap.shorten(
        "hello world",
        width=11
    ) == "hello world"


def test_shorten_empty_text():
    assert subject_textwrap.shorten("", width=10) == ""


def test_shorten_invalid_width():
    with pytest.raises(ValueError, match="invalid width"):
        subject_textwrap.shorten("hello world", width=0)


def test_dedent_basic():
    assert subject_textwrap.dedent(
        "    hello\n    world\n"
    ) == "hello\nworld\n"


def test_dedent_preserves_relative_indentation():
    assert subject_textwrap.dedent(
        "    hello\n      world\n    again\n"
    ) == "hello\n  world\nagain\n"


def test_dedent_blank_lines():
    assert subject_textwrap.dedent(
        "    hello\n        \n    world\n"
    ) == "hello\n\nworld\n"


def test_dedent_empty_text():
    assert subject_textwrap.dedent("") == ""


def test_dedent_whitespace_only_text():
    assert subject_textwrap.dedent("   \n\t\n") == "\n\n"


def test_dedent_mixed_spaces_and_tabs():
    assert subject_textwrap.dedent(
        "  hello\n  world\n"
    ) == "hello\nworld\n"

    assert subject_textwrap.dedent(
        "\thello\n\tworld\n"
    ) == "hello\nworld\n"

    assert subject_textwrap.dedent(
        "  hello\n\tworld\n"
    ) == "  hello\n\tworld\n"


def test_dedent_partial_common_prefix():
    assert subject_textwrap.dedent(
        "    hello\n  world\n"
    ) == "  hello\nworld\n"


def test_dedent_unindented_line():
    assert subject_textwrap.dedent(
        "    hello\nworld\n"
    ) == "    hello\nworld\n"


def test_indent_default():
    assert subject_textwrap.indent(
        "hello\nworld\n"
        ,
        "> "
    ) == "> hello\n> world\n"


def test_indent_skips_blank_lines():
    assert subject_textwrap.indent(
        "hello\n\nworld\n   \n",
        "> "
    ) == "> hello\n\n> world\n   \n"


def test_indent_empty_text():
    assert subject_textwrap.indent("", "> ") == ""


def test_indent_only_newline():
    assert subject_textwrap.indent("\n", "> ") == "\n"


def test_indent_custom_predicate():
    assert subject_textwrap.indent(
        "one\n two\nthree\n",
        "> ",
        predicate=lambda line: line.startswith(" ")
    ) == "one\n>  two\nthree\n"


def test_indent_predicate_receives_complete_lines():
    received = []

    def predicate(line):
        received.append(line)
        return line.startswith("a")

    result = subject_textwrap.indent(
        "abc\ndef\n",
        "# ",
        predicate=predicate
    )

    assert received == ["abc\n", "def\n"]
    assert result == "# abc\ndef\n"


def test_indent_preserves_line_endings():
    assert subject_textwrap.indent(
        "one\r\ntwo\nthree",
        "> "
    ) == "> one\r\n> two\n> three"


def test_indent_does_not_add_prefix_to_empty_string():
    assert subject_textwrap.indent("", "prefix") == ""


def test_split_hyphenated_chunks():
    wrapper = subject_textwrap.TextWrapper()
    assert wrapper._split("Look, goof-ball -- use the -b option!") == [
        "Look,", " ", "goof-", "ball", " ", "--", " ",
        "use", " ", "the", " ", "-b", " ", "option!"
    ]


def test_split_without_hyphen_breaking():
    wrapper = subject_textwrap.TextWrapper(break_on_hyphens=False)
    assert wrapper._split("Look, goof-ball -- use the -b option!") == [
        "Look,", " ", "goof-ball", " ", "--", " ",
        "use", " ", "the", " ", "-b", " ", "option!"
    ]


def test_split_removes_empty_chunks():
    wrapper = subject_textwrap.TextWrapper()
    assert wrapper._split("") == []
    assert wrapper._split("   ") == ["   "]


def test_fix_sentence_endings():
    wrapper = subject_textwrap.TextWrapper(fix_sentence_endings=True)
    chunks = ["Hello.", " ", "World"]
    wrapper._fix_sentence_endings(chunks)
    assert chunks == ["Hello.", "  ", "World"]


def test_fix_sentence_endings_only_changes_matching_chunks():
    wrapper = subject_textwrap.TextWrapper()
    chunks = ["Hello!", " ", "world", " ", "again"]
    wrapper._fix_sentence_endings(chunks)
    assert chunks == ["Hello!", "  ", "world", " ", "again"]


def test_wrap_does_not_mutate_wrapper_configuration():
    wrapper = subject_textwrap.TextWrapper(width=5)
    original = (
        wrapper.width,
        wrapper.initial_indent,
        wrapper.subsequent_indent,
        wrapper.max_lines
    )

    wrapper.wrap("one two three")

    assert (
        wrapper.width,
        wrapper.initial_indent,
        wrapper.subsequent_indent,
        wrapper.max_lines
    ) == original


def test_convenience_functions_accept_wrapper_options():
    assert subject_textwrap.wrap(
        "one two three",
        width=10,
        initial_indent="> "
    ) == ["> one two", "three"]

    assert subject_textwrap.fill(
        "one two three",
        width=10,
        initial_indent="> "
    ) == "> one two\nthree"


def test_all_public_exports():
    assert subject_textwrap.__all__ == [
        "TextWrapper",
        "wrap",
        "fill",
        "dedent",
        "indent",
        "shorten"
    ]


def test_textwrapper_fill_uses_wrap():
    wrapper = subject_textwrap.TextWrapper(width=6)
    assert wrapper.fill("one two three") == "one\ntwo\nthree"


def test_max_lines_with_initial_indent():
    assert subject_textwrap.wrap(
        "one two three",
        width=12,
        initial_indent="> ",
        max_lines=1
    ) == ["> one two..."]


def test_drop_whitespace_at_start_and_end():
    assert subject_textwrap.wrap(
        "   hello world   ",
        width=20
    ) == ["hello world"]


def test_long_word_with_width_one():
    assert subject_textwrap.wrap(
        "abc",
        width=1
    ) == ["a", "b", "c"]


def test_long_word_with_indent_exceeding_width():
    assert subject_textwrap.wrap(
        "abc",
        width=2,
        initial_indent=">>>>"
    ) == [">>>>a", "b", "c"]


def test_nonbreaking_hyphen_is_not_treated_as_break_point():
    assert subject_textwrap.wrap(
        "foo\u2011bar",
        width=20
    ) == ["foo\u2011bar"]


def test_unicode_words():
    assert subject_textwrap.wrap(
        "café résumé",
        width=20
    ) == ["café résumé"]


def test_indent_predicate_can_select_every_line():
    assert subject_textwrap.indent(
        "a\n\nb\n",
        "> ",
        predicate=lambda line: True
    ) == "> a\n> \n> b\n"


def test_dedent_does_not_change_unindented_text():
    text = "hello\nworld\n"
    assert subject_textwrap.dedent(text) == text


def test_wrap_with_width_larger_than_text():
    assert subject_textwrap.wrap(
        "short text",
        width=100
    ) == ["short text"]


def test_wrap_preserves_internal_multiple_spaces():
    assert subject_textwrap.wrap(
        "one  two",
        width=20,
        drop_whitespace=False
    ) == ["one  two"]


def test_wrap_with_replacement_and_tab_expansion():
    assert subject_textwrap.wrap(
        "a\tb\nc",
        width=20,
        tabsize=4
    ) == ["a   b c"]


def test_max_lines_with_custom_placeholder_and_indent():
    assert subject_textwrap.wrap(
        "one two three four",
        width=12,
        initial_indent="> ",
        subsequent_indent="  ",
        max_lines=1,
        placeholder="..."
    ) == ["> one two..."]