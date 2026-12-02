import os
import re

import pytest

import subject_fnmatch


def test_fnmatch_star_matches_everything():
    assert subject_fnmatch.fnmatch("file.txt", "*")
    assert subject_fnmatch.fnmatch("", "*")
    assert subject_fnmatch.fnmatch(".hidden", "*")


def test_fnmatch_question_mark_matches_one_character():
    assert subject_fnmatch.fnmatch("a", "?")
    assert subject_fnmatch.fnmatch("abc", "a?c")
    assert not subject_fnmatch.fnmatch("", "?")
    assert not subject_fnmatch.fnmatch("ab", "?")


def test_fnmatch_character_classes():
    assert subject_fnmatch.fnmatch("a", "[abc]")
    assert subject_fnmatch.fnmatch("b", "[abc]")
    assert not subject_fnmatch.fnmatch("d", "[abc]")
    assert subject_fnmatch.fnmatch("5", "[0-9]")
    assert not subject_fnmatch.fnmatch("x", "[0-9]")


def test_fnmatch_negated_character_classes():
    assert subject_fnmatch.fnmatch("x", "[!abc]")
    assert not subject_fnmatch.fnmatch("a", "[!abc]")
    assert subject_fnmatch.fnmatch("5", "[!a-z]")


def test_fnmatch_combined_patterns():
    assert subject_fnmatch.fnmatch("report.txt", "*.txt")
    assert subject_fnmatch.fnmatch("file1.txt", "file?.txt")
    assert subject_fnmatch.fnmatch("image01.png", "image[0-9][0-9].png")
    assert not subject_fnmatch.fnmatch("imageab.png", "image[0-9][0-9].png")


def test_fnmatch_star_matches_newlines():
    assert subject_fnmatch.fnmatch("first\nsecond", "*")
    assert subject_fnmatch.fnmatch("first\nsecond.txt", "*.txt")


def test_fnmatch_initial_period_is_not_special():
    assert subject_fnmatch.fnmatch(".hidden", "*")
    assert subject_fnmatch.fnmatch(".hidden", ".*")
    assert not subject_fnmatch.fnmatch(".hidden", "?.txt")


def test_fnmatchcase_is_case_sensitive():
    assert subject_fnmatch.fnmatchcase("file.txt", "file.txt")
    assert not subject_fnmatch.fnmatchcase("FILE.TXT", "file.txt")
    assert not subject_fnmatch.fnmatchcase("file.txt", "FILE.TXT")


def test_fnmatch_uses_platform_case_normalization():
    if os.path.normcase("A") == "a":
        assert subject_fnmatch.fnmatch("FILE.TXT", "file.txt")
    else:
        assert not subject_fnmatch.fnmatch("FILE.TXT", "file.txt")


def test_fnmatchcase_does_not_normalize_case():
    assert subject_fnmatch.fnmatchcase("ABC", "ABC")
    assert not subject_fnmatch.fnmatchcase("ABC", "abc")


def test_fnmatchcase_returns_boolean():
    assert subject_fnmatch.fnmatchcase("abc", "a*") is True
    assert subject_fnmatch.fnmatchcase("xyz", "a*") is False


def test_filter_returns_only_matching_names():
    names = ["a.txt", "b.py", "c.txt", "d.md"]
    assert subject_fnmatch.filter(names, "*.txt") == ["a.txt", "c.txt"]


def test_filter_preserves_original_order():
    names = ["z.txt", "a.txt", "m.txt"]
    assert subject_fnmatch.filter(names, "*.txt") == names


def test_filter_preserves_original_name_values():
    names = ["File.TXT", "file.txt", "other.py"]
    result = subject_fnmatch.filter(names, "*.txt")

    if os.path.normcase("A") == "a":
        assert result == names[:2]
    else:
        assert result == ["file.txt"]


def test_filter_accepts_generators():
    names = (name for name in ["a.py", "b.txt", "c.py"])
    assert subject_fnmatch.filter(names, "*.py") == ["a.py", "c.py"]


def test_filter_accepts_empty_iterable():
    assert subject_fnmatch.filter([], "*.txt") == []


def test_filter_with_no_matches():
    assert subject_fnmatch.filter(["a.py", "b.py"], "*.txt") == []


def test_filter_does_not_modify_input_list():
    names = ["a.txt", "b.py"]
    original = names.copy()

    subject_fnmatch.filter(names, "*.txt")

    assert names == original


def test_translate_returns_string():
    result = subject_fnmatch.translate("*.txt")
    assert isinstance(result, str)


@pytest.mark.parametrize(
    ("pattern", "matching", "nonmatching"),
    [
        ("*", ["", "abc", ".hidden", "a\nb"], []),
        ("?", ["a"], ["", "ab"]),
        ("abc", ["abc"], ["ABC", "abcd"]),
        ("a*b", ["ab", "axb", "a123b"], ["a", "b", "ac"]),
        ("a?b", ["acb", "a1b"], ["ab", "a12b"]),
        ("[abc]", ["a", "b", "c"], ["d", "ab"]),
        ("[!abc]", ["d", "x", "1"], ["a", "b", "c"]),
        ("[0-9]", ["0", "5", "9"], ["a", "10"]),
        ("*.txt", ["a.txt", ".txt", "report.txt"], ["a.py"]),
        ("file[0-9].*", ["file1.txt", "file9.py"], ["filea.txt"]),
    ],
)
def test_translate_produces_matching_regular_expression(
    pattern, matching, nonmatching
):
    regex = re.compile(subject_fnmatch.translate(pattern))

    for name in matching:
        assert regex.match(name) is not None

    for name in nonmatching:
        assert regex.match(name) is None


def test_translate_regex_is_anchored_to_entire_name():
    regex = re.compile(subject_fnmatch.translate("abc"))

    assert regex.match("abc") is not None
    assert regex.match("abcd") is None
    assert regex.match("xabc") is None


def test_translate_regex_matches_newlines():
    regex = re.compile(subject_fnmatch.translate("*"))

    assert regex.match("a\nb") is not None


def test_translate_escapes_regular_expression_metacharacters():
    pattern = "file.txt"
    regex = re.compile(subject_fnmatch.translate(pattern))

    assert regex.match("file.txt") is not None
    assert regex.match("fileXtxt") is None


def test_translate_compresses_consecutive_stars_semantically():
    assert subject_fnmatch.fnmatch("abcdef", "a***f")
    assert subject_fnmatch.fnmatch("af", "a***f")
    assert not subject_fnmatch.fnmatch("abcde", "a***f")


def test_translate_unclosed_character_class_treats_bracket_literally():
    assert subject_fnmatch.fnmatch("[abc", "[abc")
    assert not subject_fnmatch.fnmatch("a", "[abc")


def test_translate_empty_character_class_never_matches():
    assert not subject_fnmatch.fnmatch("a", "[]")


def test_translate_negated_empty_character_class_matches_any_character():
    assert subject_fnmatch.fnmatch("a", "[!]")
    assert subject_fnmatch.fnmatch("x", "[!]")
    assert not subject_fnmatch.fnmatch("", "[!]")


def test_translate_character_class_with_closing_bracket():
    assert subject_fnmatch.fnmatch("]", "[]]")
    assert subject_fnmatch.fnmatch("a", "[]a]")
    assert not subject_fnmatch.fnmatch("b", "[]a]")


def test_translate_escapes_caret_at_start_of_character_class():
    assert subject_fnmatch.fnmatch("^", "[^]")
    assert not subject_fnmatch.fnmatch("a", "[^]")


def test_translate_escapes_set_operation_characters():
    for char in "&~|":
        assert subject_fnmatch.fnmatch(char, f"[{char}]")
        assert not subject_fnmatch.fnmatch("x", f"[{char}]")


def test_translate_supports_character_ranges():
    assert subject_fnmatch.fnmatch("b", "[a-c]")
    assert subject_fnmatch.fnmatch("c", "[a-c]")
    assert not subject_fnmatch.fnmatch("d", "[a-c]")


def test_translate_handles_overlapping_character_ranges():
    assert subject_fnmatch.fnmatch("b", "[a-c-b-d]")
    assert subject_fnmatch.fnmatch("d", "[a-c-b-d]")
    assert not subject_fnmatch.fnmatch("e", "[a-c-b-d]")


def test_translate_can_be_combined_with_alternation():
    combined = (
        subject_fnmatch.translate("*.txt")
        + "|"
        + subject_fnmatch.translate("*.py")
    )
    regex = re.compile(combined)

    assert regex.match("file.txt") is not None
    assert regex.match("file.py") is not None
    assert regex.match("file.md") is None


def test_bytes_patterns_are_supported_by_internal_compiler():
    compile_pattern = subject_fnmatch._compile_pattern

    matcher = compile_pattern(b"*.txt")

    assert matcher(b"file.txt") is not None
    assert matcher(b"file.py") is None


def test_bytes_and_string_patterns_use_separate_cache_entries():
    compile_pattern = subject_fnmatch._compile_pattern
    compile_pattern.cache_clear()

    compile_pattern("*.txt")
    compile_pattern(b"*.txt")

    assert compile_pattern.cache_info().currsize == 2


def test_compile_pattern_caches_compiled_matchers():
    compile_pattern = subject_fnmatch._compile_pattern
    compile_pattern.cache_clear()

    first = compile_pattern("*.txt")
    second = compile_pattern("*.txt")

    assert first is second
    assert compile_pattern.cache_info().hits == 1


def test_compile_pattern_cache_can_be_cleared():
    compile_pattern = subject_fnmatch._compile_pattern
    compile_pattern.cache_clear()

    first = compile_pattern("*.txt")
    compile_pattern.cache_clear()
    second = compile_pattern("*.txt")

    assert first is not second
    assert compile_pattern.cache_info().currsize == 1


@pytest.mark.parametrize(
    "invalid_pattern",
    [None, 123, object()],
)
def test_invalid_pattern_types_raise_type_error(invalid_pattern):
    with pytest.raises(TypeError):
        subject_fnmatch.fnmatchcase("file.txt", invalid_pattern)


def test_fnmatch_rejects_non_string_name():
    with pytest.raises(TypeError):
        subject_fnmatch.fnmatch(None, "*.txt")


def test_fnmatchcase_rejects_non_string_name():
    with pytest.raises(TypeError):
        subject_fnmatch.fnmatchcase(None, "*.txt")


def test_filter_rejects_invalid_pattern_type():
    with pytest.raises(TypeError):
        subject_fnmatch.filter(["file.txt"], None)


def test_filter_rejects_invalid_name_type():
    with pytest.raises(TypeError):
        subject_fnmatch.filter(["file.txt", None], "*.txt")


def test_fnmatch_and_fnmatchcase_reject_mixed_bytes_and_strings():
    with pytest.raises(TypeError):
        subject_fnmatch.fnmatchcase(b"file.txt", "*.txt")

    with pytest.raises(TypeError):
        subject_fnmatch.fnmatchcase("file.txt", b"*.txt")


def test_translate_rejects_non_string_pattern():
    with pytest.raises(TypeError):
        subject_fnmatch.translate(None)


def test_translate_rejects_bytes_pattern():
    with pytest.raises(TypeError):
        subject_fnmatch.translate(b"*.txt")


def test_public_api_contains_expected_names():
    assert set(subject_fnmatch.__all__) == {
        "filter",
        "fnmatch",
        "fnmatchcase",
        "translate",
    }