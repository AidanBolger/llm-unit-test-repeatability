import os
import re

import pytest

import subject_fnmatch


def test_fnmatch_star_matches_everything():
    assert subject_fnmatch.fnmatch("file.txt", "*")
    assert subject_fnmatch.fnmatch("", "*")
    assert subject_fnmatch.fnmatch(".hidden", "*")
    assert subject_fnmatch.fnmatch("multiple.dots.in.name", "*")


def test_fnmatch_star_matches_zero_or_more_characters():
    assert subject_fnmatch.fnmatch("abc", "a*c")
    assert subject_fnmatch.fnmatch("ac", "a*c")
    assert subject_fnmatch.fnmatch("abbbbbc", "a*c")
    assert not subject_fnmatch.fnmatch("ab", "a*c")


def test_fnmatch_consecutive_stars():
    assert subject_fnmatch.fnmatch("anything", "**")
    assert subject_fnmatch.fnmatch("abc", "a***c")
    assert subject_fnmatch.fnmatch("ac", "a**c")


def test_fnmatch_question_mark_matches_one_character():
    assert subject_fnmatch.fnmatch("a", "?")
    assert subject_fnmatch.fnmatch("abc", "a?c")
    assert not subject_fnmatch.fnmatch("", "?")
    assert not subject_fnmatch.fnmatch("ab", "?")
    assert not subject_fnmatch.fnmatch("abcd", "a?c")


def test_fnmatch_character_classes():
    assert subject_fnmatch.fnmatch("a", "[abc]")
    assert subject_fnmatch.fnmatch("b", "[abc]")
    assert subject_fnmatch.fnmatch("c", "[abc]")
    assert not subject_fnmatch.fnmatch("d", "[abc]")
    assert not subject_fnmatch.fnmatch("ab", "[abc]")


def test_fnmatch_negated_character_classes():
    assert subject_fnmatch.fnmatch("d", "[!abc]")
    assert not subject_fnmatch.fnmatch("a", "[!abc]")
    assert not subject_fnmatch.fnmatch("b", "[!abc]")


def test_fnmatch_character_class_ranges():
    assert subject_fnmatch.fnmatch("a", "[a-z]")
    assert subject_fnmatch.fnmatch("m", "[a-z]")
    assert subject_fnmatch.fnmatch("z", "[a-z]")
    assert not subject_fnmatch.fnmatch("A", "[a-z]")
    assert not subject_fnmatch.fnmatch("1", "[a-z]")


def test_fnmatch_initial_period_is_not_special():
    assert subject_fnmatch.fnmatch(".hidden", "*")
    assert subject_fnmatch.fnmatch(".hidden", ".*")
    assert subject_fnmatch.fnmatch(".hidden", "?hidden")
    assert subject_fnmatch.fnmatch(".hidden", "[.]hidden")


def test_fnmatch_requires_full_filename_match():
    assert subject_fnmatch.fnmatch("file.txt", "file.txt")
    assert not subject_fnmatch.fnmatch("prefix_file.txt", "file.txt")
    assert not subject_fnmatch.fnmatch("file.txt.bak", "file.txt")


def test_fnmatch_case_normalization():
    expected = os.path.normcase("FILE.TXT") == os.path.normcase("file.txt")
    assert subject_fnmatch.fnmatch("FILE.TXT", "file.txt") is expected


def test_fnmatchcase_preserves_case():
    assert subject_fnmatch.fnmatchcase("file.txt", "file.txt")
    assert not subject_fnmatch.fnmatchcase("FILE.TXT", "file.txt")
    assert not subject_fnmatch.fnmatchcase("file.txt", "FILE.TXT")
    assert subject_fnmatch.fnmatchcase("FILE.TXT", "FILE.TXT")


def test_fnmatchcase_does_not_normalize_arguments():
    assert subject_fnmatch.fnmatchcase("AbC", "A?C")
    assert not subject_fnmatch.fnmatchcase("abc", "A?C")


def test_filter_returns_matching_names_in_original_order():
    names = ["a.txt", "b.py", "c.txt", "d.md", "e.txt"]
    assert subject_fnmatch.filter(names, "*.txt") == [
        "a.txt",
        "c.txt",
        "e.txt",
    ]


def test_filter_preserves_original_name_values():
    names = ["FILE.TXT", "file.txt", "other.py"]
    expected = [
        name
        for name in names
        if subject_fnmatch.fnmatch(name, "*.txt")
    ]
    assert subject_fnmatch.filter(names, "*.txt") == expected


def test_filter_accepts_generators():
    names = (name for name in ["a.py", "b.txt", "c.py"])
    assert subject_fnmatch.filter(names, "*.py") == ["a.py", "c.py"]


def test_filter_with_empty_iterable():
    assert subject_fnmatch.filter([], "*") == []


def test_filter_with_no_matches():
    assert subject_fnmatch.filter(["a.py", "b.py"], "*.txt") == []


def test_filter_with_multiple_matching_patterns():
    names = ["abc", "adc", "a-c", "ac"]
    assert subject_fnmatch.filter(names, "a?c") == [
        "abc",
        "adc",
        "a-c",
    ]


def test_translate_returns_string():
    result = subject_fnmatch.translate("*.txt")
    assert isinstance(result, str)


def test_translate_returns_anchored_regular_expression():
    result = subject_fnmatch.translate("*.txt")
    assert result.startswith("(?s:")
    assert result.endswith(r")\Z")


def test_translate_star():
    regex = re.compile(subject_fnmatch.translate("*"))
    assert regex.match("")
    assert regex.match("anything")
    assert regex.match("multiple\nlines")


def test_translate_question_mark():
    regex = re.compile(subject_fnmatch.translate("?"))
    assert regex.match("a")
    assert regex.match("\n")
    assert not regex.match("")
    assert not regex.match("ab")


def test_translate_escapes_regex_metacharacters():
    for character in ".^$+{}()|":
        pattern = subject_fnmatch.translate(character)
        regex = re.compile(pattern)
        assert regex.match(character)
        assert not regex.match("x")


def test_translate_literal_backslash():
    pattern = subject_fnmatch.translate("\\")
    regex = re.compile(pattern)
    assert regex.match("\\")
    assert not regex.match("x")


def test_translate_unclosed_character_class():
    regex = re.compile(subject_fnmatch.translate("[abc"))
    assert regex.match("[abc")
    assert not regex.match("a")


def test_translate_character_class_with_initial_closing_bracket():
    regex = re.compile(subject_fnmatch.translate("[]a]"))
    assert regex.match("]")
    assert regex.match("a")
    assert not regex.match("b")


def test_translate_empty_character_class():
    regex = re.compile(subject_fnmatch.translate("[]"))
    assert not regex.match("")
    assert not regex.match("a")


def test_translate_negated_empty_character_class():
    regex = re.compile(subject_fnmatch.translate("[!]"))
    assert regex.match("a")
    assert regex.match("]")
    assert not regex.match("")


def test_translate_character_class_with_caret():
    regex = re.compile(subject_fnmatch.translate("[^a]"))
    assert regex.match("^")
    assert regex.match("a")
    assert not regex.match("b")


def test_translate_character_class_with_bracket():
    regex = re.compile(subject_fnmatch.translate("[[]"))
    assert regex.match("[")
    assert not regex.match("a")


def test_translate_character_class_with_backslash():
    regex = re.compile(subject_fnmatch.translate(r"[\\]"))
    assert regex.match("\\")
    assert not regex.match("a")


def test_translate_character_class_with_set_operators():
    for character in "&~|":
        regex = re.compile(subject_fnmatch.translate(f"[{character}]"))
        assert regex.match(character)
        assert not regex.match("a")


def test_translate_character_class_with_range():
    regex = re.compile(subject_fnmatch.translate("[a-z]"))
    assert regex.match("a")
    assert regex.match("m")
    assert regex.match("z")
    assert not regex.match("A")


def test_translate_invalid_or_empty_range_handling():
    regex = re.compile(subject_fnmatch.translate("[z-a]"))
    assert not regex.match("z")
    assert not regex.match("a")


def test_translate_multiple_stars_and_literals():
    regex = re.compile(subject_fnmatch.translate("a*b*c"))
    assert regex.match("abc")
    assert regex.match("axybzzc")
    assert not regex.match("ac")
    assert not regex.match("abx")


def test_translate_matches_newlines():
    assert subject_fnmatch.fnmatchcase("a\nb", "a*b")
    assert subject_fnmatch.fnmatchcase("a\nb", "a?b")


def test_translate_star_matches_minimal_intermediate_segments():
    regex = re.compile(subject_fnmatch.translate("*a*b"))
    assert regex.match("aab")
    assert regex.match("xxaYYb")
    assert regex.match("aaaaab")
    assert not regex.match("xxac")


def test_translate_results_can_be_joined_with_alternation():
    combined = (
        subject_fnmatch.translate("*.txt")
        + "|"
        + subject_fnmatch.translate("*.py")
    )
    regex = re.compile(combined)
    assert regex.match("file.txt")
    assert regex.match("file.py")
    assert not regex.match("file.md")


def test_bytes_patterns_are_supported():
    assert subject_fnmatch.fnmatchcase(b"file.txt", b"*.txt")
    assert subject_fnmatch.fnmatchcase(b"file.py", b"*.py")
    assert not subject_fnmatch.fnmatchcase(b"file.py", b"*.txt")


def test_bytes_patterns_match_bytes_names():
    assert subject_fnmatch.fnmatchcase(b"abc", b"a?c")
    assert subject_fnmatch.fnmatchcase(b"abc", b"[a-z][a-z][a-z]")
    assert not subject_fnmatch.fnmatchcase(b"abc", b"[0-9]*")


def test_bytes_patterns_preserve_byte_values():
    name = b"\xff.txt"
    assert subject_fnmatch.fnmatchcase(name, b"*.txt")
    assert not subject_fnmatch.fnmatchcase(name, b"*.py")


def test_string_and_bytes_pattern_caches_are_distinct():
    subject_fnmatch._compile_pattern.cache_clear()

    subject_fnmatch.fnmatchcase("abc", "*")
    subject_fnmatch.fnmatchcase(b"abc", b"*")

    info = subject_fnmatch._compile_pattern.cache_info()
    assert info.misses == 2
    assert info.currsize == 2


def test_pattern_compilation_is_cached():
    subject_fnmatch._compile_pattern.cache_clear()

    assert subject_fnmatch.fnmatchcase("abc", "*.txt") is False
    first_info = subject_fnmatch._compile_pattern.cache_info()

    assert subject_fnmatch.fnmatchcase("file.txt", "*.txt") is True
    second_info = subject_fnmatch._compile_pattern.cache_info()

    assert first_info.misses == 1
    assert second_info.misses == 1
    assert second_info.hits == 1


def test_pattern_cache_has_expected_maximum_size():
    assert subject_fnmatch._compile_pattern.cache_info().maxsize == 32768


def test_filter_normalizes_pattern_once():
    names = ["a.txt", "b.py"]
    result = subject_fnmatch.filter(names, "*.txt")
    assert result == ["a.txt"]


@pytest.mark.parametrize(
    "name,pattern",
    [
        ("", ""),
        ("a", "a"),
        ("abc", "abc"),
        ("abc", "a*c"),
        ("abc", "a?c"),
        ("a", "[a]"),
        ("b", "[!a]"),
    ],
)
def test_additional_matching_cases(name, pattern):
    assert subject_fnmatch.fnmatchcase(name, pattern)


@pytest.mark.parametrize(
    "name,pattern",
    [
        ("", "?"),
        ("a", ""),
        ("abc", "abd"),
        ("abc", "a?"),
        ("abc", "[0-9]"),
        ("a", "[!a]"),
    ],
)
def test_additional_nonmatching_cases(name, pattern):
    assert not subject_fnmatch.fnmatchcase(name, pattern)


def test_invalid_regex_pattern_raises_error():
    with pytest.raises(re.error):
        subject_fnmatch.fnmatchcase("anything", "[")


def test_non_string_name_raises_type_error():
    with pytest.raises(TypeError):
        subject_fnmatch.fnmatchcase(123, "*")


def test_non_string_pattern_raises_type_error():
    with pytest.raises(TypeError):
        subject_fnmatch.fnmatchcase("abc", 123)


def test_bytes_name_with_string_pattern_raises_type_error():
    with pytest.raises(TypeError):
        subject_fnmatch.fnmatchcase(b"abc", "*")


def test_string_name_with_bytes_pattern_raises_type_error():
    with pytest.raises(TypeError):
        subject_fnmatch.fnmatchcase("abc", b"*")


def test_translate_non_string_pattern_raises_type_error():
    with pytest.raises(TypeError):
        subject_fnmatch.translate(123)


def test_filter_with_invalid_pattern_raises_error():
    with pytest.raises(re.error):
        subject_fnmatch.filter(["a", "b"], "[")


def test_filter_with_non_iterable_names_raises_type_error():
    with pytest.raises(TypeError):
        subject_fnmatch.filter(None, "*")


def test_public_exports():
    assert subject_fnmatch.__all__ == [
        "filter",
        "fnmatch",
        "fnmatchcase",
        "translate",
    ]