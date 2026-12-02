import os
import re

import pytest

import subject_fnmatch


def test_fnmatch_star_matches_everything():
    assert subject_fnmatch.fnmatch("file.txt", "*") is True
    assert subject_fnmatch.fnmatch("", "*") is True
    assert subject_fnmatch.fnmatch(".hidden", "*") is True


def test_fnmatch_star_matches_multiple_characters():
    assert subject_fnmatch.fnmatch("report.txt", "*.txt") is True
    assert subject_fnmatch.fnmatch("report.txt", "*.csv") is False
    assert subject_fnmatch.fnmatch("archive.tar.gz", "*.gz") is True


def test_fnmatch_question_mark_matches_exactly_one_character():
    assert subject_fnmatch.fnmatch("a", "?") is True
    assert subject_fnmatch.fnmatch("", "?") is False
    assert subject_fnmatch.fnmatch("ab", "?") is False
    assert subject_fnmatch.fnmatch("ab", "??") is True
    assert subject_fnmatch.fnmatch("file1.txt", "file?.txt") is True
    assert subject_fnmatch.fnmatch("file12.txt", "file?.txt") is False


def test_fnmatch_character_classes():
    assert subject_fnmatch.fnmatch("a", "[abc]") is True
    assert subject_fnmatch.fnmatch("b", "[abc]") is True
    assert subject_fnmatch.fnmatch("d", "[abc]") is False
    assert subject_fnmatch.fnmatch("5", "[0-9]") is True
    assert subject_fnmatch.fnmatch("x", "[0-9]") is False


def test_fnmatch_negated_character_classes():
    assert subject_fnmatch.fnmatch("a", "[!abc]") is False
    assert subject_fnmatch.fnmatch("d", "[!abc]") is True
    assert subject_fnmatch.fnmatch("5", "[!0-9]") is False
    assert subject_fnmatch.fnmatch("x", "[!0-9]") is True


def test_fnmatch_character_classes_match_one_character():
    assert subject_fnmatch.fnmatch("ab", "[ab]") is False
    assert subject_fnmatch.fnmatch("", "[ab]") is False
    assert subject_fnmatch.fnmatch("a", "[ab]") is True


def test_fnmatch_initial_period_is_not_special():
    assert subject_fnmatch.fnmatch(".hidden", "*") is True
    assert subject_fnmatch.fnmatch(".hidden", ".*") is True
    assert subject_fnmatch.fnmatch(".hidden", "?hidden") is True


def test_fnmatch_consecutive_stars():
    assert subject_fnmatch.fnmatch("filename.txt", "***.txt") is True
    assert subject_fnmatch.fnmatch("filename.csv", "***.txt") is False
    assert subject_fnmatch.fnmatch("", "***") is True


def test_fnmatch_case_normalization():
    assert subject_fnmatch.fnmatch("FILE.TXT", "file.txt") == (
        subject_fnmatch.fnmatch(
            os.path.normcase("FILE.TXT"),
            os.path.normcase("file.txt"),
        )
    )


def test_fnmatchcase_is_case_sensitive():
    assert subject_fnmatch.fnmatchcase("file.txt", "file.txt") is True
    assert subject_fnmatch.fnmatchcase("FILE.TXT", "file.txt") is False
    assert subject_fnmatch.fnmatchcase("file.txt", "FILE.TXT") is False


def test_fnmatchcase_does_not_normalize_case():
    assert subject_fnmatch.fnmatchcase("AbC", "AbC") is True
    assert subject_fnmatch.fnmatchcase("AbC", "abc") is False


def test_fnmatchcase_matches_unicode():
    assert subject_fnmatch.fnmatchcase("café.txt", "*.txt") is True
    assert subject_fnmatch.fnmatchcase("é", "?") is True


def test_filter_returns_matching_names_in_original_order():
    names = ["a.txt", "b.csv", "c.txt", "d.md"]
    assert subject_fnmatch.filter(names, "*.txt") == ["a.txt", "c.txt"]


def test_filter_returns_empty_list_when_nothing_matches():
    assert subject_fnmatch.filter(["a.txt", "b.csv"], "*.md") == []


def test_filter_accepts_empty_iterable():
    assert subject_fnmatch.filter([], "*") == []


def test_filter_accepts_generator():
    names = (name for name in ["a.py", "b.txt", "c.py"])
    assert subject_fnmatch.filter(names, "*.py") == ["a.py", "c.py"]


def test_filter_does_not_modify_input_list():
    names = ["a.txt", "b.csv", "c.txt"]
    original = names.copy()

    result = subject_fnmatch.filter(names, "*.txt")

    assert result == ["a.txt", "c.txt"]
    assert names == original


def test_translate_returns_regular_expression_string():
    result = subject_fnmatch.translate("*.txt")

    assert isinstance(result, str)
    assert re.compile(result).fullmatch("file.txt") is not None
    assert re.compile(result).fullmatch("file.csv") is None


def test_translate_anchors_match_to_entire_string():
    regex = re.compile(subject_fnmatch.translate("file"))

    assert regex.match("file") is not None
    assert regex.match("file.txt") is None
    assert regex.match("xfile") is None


def test_translate_uses_dotall_behavior():
    regex = re.compile(subject_fnmatch.translate("*"))

    assert regex.match("first\nsecond") is not None
    assert regex.match("") is not None


def test_translate_escapes_regular_expression_metacharacters():
    pattern = "file.txt"
    regex = re.compile(subject_fnmatch.translate(pattern))

    assert regex.match("file.txt") is not None
    assert regex.match("fileXtxt") is None
    assert regex.match("file[txt") is None


def test_translate_question_mark():
    regex = re.compile(subject_fnmatch.translate("a?c"))

    assert regex.match("abc") is not None
    assert regex.match("a\nc") is not None
    assert regex.match("ac") is None
    assert regex.match("abbc") is None


def test_translate_character_range():
    regex = re.compile(subject_fnmatch.translate("[a-c]"))

    assert regex.match("a") is not None
    assert regex.match("b") is not None
    assert regex.match("c") is not None
    assert regex.match("d") is None


def test_translate_negated_character_class():
    regex = re.compile(subject_fnmatch.translate("[!a-c]"))

    assert regex.match("d") is not None
    assert regex.match("a") is None
    assert regex.match("b") is None


def test_translate_unclosed_character_class_is_literal():
    regex = re.compile(subject_fnmatch.translate("[abc"))

    assert regex.match("[abc") is not None
    assert regex.match("abc") is None


def test_translate_empty_character_class_never_matches():
    regex = re.compile(subject_fnmatch.translate("[]"))

    assert regex.match("") is None
    assert regex.match("a") is None


def test_translate_negated_empty_character_class_matches_any_character():
    regex = re.compile(subject_fnmatch.translate("[!]"))

    assert regex.match("a") is not None
    assert regex.match("1") is not None
    assert regex.match("\n") is not None
    assert regex.match("") is None


def test_translate_character_class_with_closing_bracket():
    regex = re.compile(subject_fnmatch.translate("[]a]"))

    assert regex.match("]") is not None
    assert regex.match("a") is not None
    assert regex.match("b") is None


def test_translate_escapes_set_operation_characters():
    for character in "&~|":
        regex = re.compile(subject_fnmatch.translate(f"[{character}]"))
        assert regex.match(character) is not None
        assert regex.match("a") is None


def test_translate_handles_multiple_stars():
    regex = re.compile(subject_fnmatch.translate("a**b"))

    assert regex.match("ab") is not None
    assert regex.match("axyzb") is not None
    assert regex.match("a\nb") is not None
    assert regex.match("ac") is None


def test_translate_handles_trailing_star():
    regex = re.compile(subject_fnmatch.translate("abc*"))

    assert regex.match("abc") is not None
    assert regex.match("abcdef") is not None
    assert regex.match("ab") is None


def test_translate_handles_leading_star():
    regex = re.compile(subject_fnmatch.translate("*abc"))

    assert regex.match("abc") is not None
    assert regex.match("xyzabc") is not None
    assert regex.match("xyzab") is None


def test_translate_handles_multiple_fixed_segments():
    regex = re.compile(subject_fnmatch.translate("*ab*cd*"))

    assert regex.match("abcd") is not None
    assert regex.match("xyzab123cd456") is not None
    assert regex.match("xyzcd123ab") is None


def test_translate_results_can_be_combined_with_alternation():
    first = subject_fnmatch.translate("*.txt")
    second = subject_fnmatch.translate("*.csv")
    regex = re.compile(first + "|" + second)

    assert regex.match("file.txt") is not None
    assert regex.match("file.csv") is not None
    assert regex.match("file.md") is None


def test_translate_empty_pattern():
    regex = re.compile(subject_fnmatch.translate(""))

    assert regex.match("") is not None
    assert regex.match("a") is None


def test_translate_only_question_marks():
    regex = re.compile(subject_fnmatch.translate("???"))

    assert regex.match("abc") is not None
    assert regex.match("ab") is None
    assert regex.match("abcd") is None


def test_translate_only_character_class():
    regex = re.compile(subject_fnmatch.translate("[0-9]"))

    assert regex.match("7") is not None
    assert regex.match("a") is None


def test_bytes_patterns_are_supported_by_compilation_and_matching():
    assert subject_fnmatch.fnmatchcase(b"file.txt", b"*.txt") is True
    assert subject_fnmatch.fnmatchcase(b"file.csv", b"*.txt") is False


def test_bytes_patterns_are_case_sensitive():
    assert subject_fnmatch.fnmatchcase(b"FILE.TXT", b"file.txt") is False
    assert subject_fnmatch.fnmatchcase(b"file.txt", b"file.txt") is True


def test_bytes_patterns_support_single_byte_wildcards():
    assert subject_fnmatch.fnmatchcase(b"a", b"?") is True
    assert subject_fnmatch.fnmatchcase(b"ab", b"??") is True
    assert subject_fnmatch.fnmatchcase(b"abc", b"?") is False


def test_bytes_pattern_supports_character_classes():
    assert subject_fnmatch.fnmatchcase(b"5", b"[0-9]") is True
    assert subject_fnmatch.fnmatchcase(b"a", b"[0-9]") is False


def test_bytes_pattern_supports_latin1_values():
    assert subject_fnmatch.fnmatchcase(b"\xe9", b"?") is True
    assert subject_fnmatch.fnmatchcase(b"\xe9", b"[a-z]") is False


def test_string_and_bytes_patterns_are_distinct_cache_entries():
    subject_fnmatch.fnmatchcase("abc", "*")
    subject_fnmatch.fnmatchcase(b"abc", b"*")

    cache_info = subject_fnmatch._compile_pattern.cache_info()

    assert cache_info.hits >= 0
    assert cache_info.currsize >= 2


def test_compile_pattern_uses_lru_cache():
    subject_fnmatch._compile_pattern.cache_clear()

    subject_fnmatch.fnmatchcase("example.txt", "*.txt")
    first = subject_fnmatch._compile_pattern.cache_info()

    subject_fnmatch.fnmatchcase("another.txt", "*.txt")
    second = subject_fnmatch._compile_pattern.cache_info()

    assert first.misses == 1
    assert second.misses == 1
    assert second.hits == 1


def test_compile_pattern_cache_distinguishes_typed_arguments():
    subject_fnmatch._compile_pattern.cache_clear()

    subject_fnmatch._compile_pattern("*")
    subject_fnmatch._compile_pattern(b"*")

    info = subject_fnmatch._compile_pattern.cache_info()

    assert info.misses == 2
    assert info.currsize == 2


def test_compile_pattern_cache_can_be_cleared():
    subject_fnmatch._compile_pattern.cache_clear()

    subject_fnmatch.fnmatchcase("abc", "*")
    assert subject_fnmatch._compile_pattern.cache_info().currsize == 1

    subject_fnmatch._compile_pattern.cache_clear()

    assert subject_fnmatch._compile_pattern.cache_info().currsize == 0


def test_invalid_pattern_type_raises_type_error():
    with pytest.raises(TypeError):
        subject_fnmatch.fnmatchcase("abc", None)


def test_invalid_name_type_raises_type_error():
    with pytest.raises(TypeError):
        subject_fnmatch.fnmatchcase(None, "*")


def test_mixed_bytes_and_string_arguments_raise_type_error():
    with pytest.raises(TypeError):
        subject_fnmatch.fnmatchcase(b"abc", "*")

    with pytest.raises(TypeError):
        subject_fnmatch.fnmatchcase("abc", b"*")


def test_translate_rejects_non_string_pattern():
    with pytest.raises(TypeError):
        subject_fnmatch.translate(None)


def test_translate_rejects_bytes_pattern():
    with pytest.raises(TypeError):
        subject_fnmatch.translate(b"*.txt")


def test_filter_rejects_non_iterable_names():
    with pytest.raises(TypeError):
        subject_fnmatch.filter(None, "*")


def test_filter_rejects_invalid_pattern_type():
    with pytest.raises(TypeError):
        subject_fnmatch.filter(["abc"], None)


def test_fnmatch_rejects_none_arguments():
    with pytest.raises(TypeError):
        subject_fnmatch.fnmatch(None, "*")

    with pytest.raises(TypeError):
        subject_fnmatch.fnmatch("abc", None)


def test_fnmatch_rejects_mixed_bytes_and_string_arguments():
    with pytest.raises(TypeError):
        subject_fnmatch.fnmatch(b"abc", "*")

    with pytest.raises(TypeError):
        subject_fnmatch.fnmatch("abc", b"*")


def test_all_public_names_are_exported():
    assert subject_fnmatch.__all__ == [
        "filter",
        "fnmatch",
        "fnmatchcase",
        "translate",
    ]