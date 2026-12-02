import os
import re

import pytest

import subject_fnmatch


def test_fnmatch_basic_patterns():
    assert subject_fnmatch.fnmatch("file.txt", "*.txt") is True
    assert subject_fnmatch.fnmatch("file.txt", "file.*") is True
    assert subject_fnmatch.fnmatch("file.txt", "*") is True
    assert subject_fnmatch.fnmatch("file.txt", "file.txt") is True
    assert subject_fnmatch.fnmatch("file.txt", "file.csv") is False


def test_fnmatch_question_mark():
    assert subject_fnmatch.fnmatch("cat", "c?t") is True
    assert subject_fnmatch.fnmatch("cat", "??t") is True
    assert subject_fnmatch.fnmatch("cat", "????") is False
    assert subject_fnmatch.fnmatch("", "?") is False
    assert subject_fnmatch.fnmatch("a", "?") is True


def test_fnmatch_character_classes():
    assert subject_fnmatch.fnmatch("cat", "[abc]at") is True
    assert subject_fnmatch.fnmatch("bat", "[abc]at") is True
    assert subject_fnmatch.fnmatch("rat", "[abc]at") is False
    assert subject_fnmatch.fnmatch("5", "[0-9]") is True
    assert subject_fnmatch.fnmatch("x", "[!0-9]") is True
    assert subject_fnmatch.fnmatch("5", "[!0-9]") is False


def test_fnmatch_initial_period_is_not_special():
    assert subject_fnmatch.fnmatch(".hidden", "*") is True
    assert subject_fnmatch.fnmatch(".hidden", ".*") is True
    assert subject_fnmatch.fnmatch(".hidden", "?hidden") is True


def test_fnmatch_empty_strings():
    assert subject_fnmatch.fnmatch("", "") is True
    assert subject_fnmatch.fnmatch("", "*") is True
    assert subject_fnmatch.fnmatch("", "?") is False
    assert subject_fnmatch.fnmatch("abc", "") is False


def test_fnmatch_consecutive_stars():
    assert subject_fnmatch.fnmatch("anything", "**") is True
    assert subject_fnmatch.fnmatch("abc", "a**c") is True
    assert subject_fnmatch.fnmatch("abc", "***a***c***") is True
    assert subject_fnmatch.fnmatch("abc", "a**d") is False


def test_fnmatch_case_sensitive():
    assert subject_fnmatch.fnmatchcase("File.txt", "*.txt") is True
    assert subject_fnmatch.fnmatchcase("File.txt", "*.TXT") is False
    assert subject_fnmatch.fnmatchcase("abc", "ABC") is False
    assert subject_fnmatch.fnmatchcase("abc", "abc") is True


def test_fnmatch_case_normalization():
    if os.path.normcase("A") == os.path.normcase("a"):
        assert subject_fnmatch.fnmatch("File.TXT", "*.txt") is True
        assert subject_fnmatch.fnmatch("FILE.txt", "file.TXT") is True
        assert subject_fnmatch.fnmatchcase("File.TXT", "*.txt") is False
    else:
        assert subject_fnmatch.fnmatch("File.TXT", "*.txt") is False
        assert subject_fnmatch.fnmatch("File.TXT", "*.TXT") is True


def test_filter_preserves_order_and_original_names():
    names = ["a.py", "b.txt", "c.py", "d.pyc"]
    assert subject_fnmatch.filter(names, "*.py") == ["a.py", "c.py"]


def test_filter_accepts_iterables():
    names = (name for name in ["one.txt", "two.py", "three.txt"])
    assert subject_fnmatch.filter(names, "*.txt") == ["one.txt", "three.txt"]


def test_filter_empty_iterable():
    assert subject_fnmatch.filter([], "*.txt") == []


def test_filter_no_matches():
    assert subject_fnmatch.filter(["a.py", "b.py"], "*.txt") == []


def test_filter_does_not_modify_input():
    names = ["a.py", "b.txt", "c.py"]
    original = names.copy()

    result = subject_fnmatch.filter(names, "*.py")

    assert result == ["a.py", "c.py"]
    assert names == original


def test_filter_case_normalization():
    names = ["File.TXT", "file.txt", "other.csv"]

    if os.path.normcase("A") == os.path.normcase("a"):
        assert subject_fnmatch.filter(names, "*.txt") == [
            "File.TXT",
            "file.txt",
        ]
    else:
        assert subject_fnmatch.filter(names, "*.txt") == ["file.txt"]


def test_translate_returns_string():
    result = subject_fnmatch.translate("*.txt")

    assert isinstance(result, str)
    assert result.startswith("(?s:")
    assert result.endswith(r"\Z")


@pytest.mark.parametrize(
    ("pattern", "matching", "nonmatching"),
    [
        ("*", ["", "a", "abc", "a\nb"], []),
        ("?", ["a", "\n"], ["", "ab"]),
        ("abc", ["abc"], ["ABC", "abcd", "xabc"]),
        ("*.txt", ["a.txt", ".txt", "file.name.txt"], ["a.csv"]),
        ("file?.txt", ["file1.txt", "filea.txt"], ["file.txt", "file12.txt"]),
        ("[abc]", ["a", "b", "c"], ["d", "ab"]),
        ("[!abc]", ["d", "x"], ["a", "b", "c"]),
        ("[0-9]", ["0", "5", "9"], ["a", "10"]),
        ("", [""], ["a"]),
        ("**", ["", "a", "abc"], []),
    ],
)
def test_translate_regex_matches_expected_strings(
    pattern, matching, nonmatching
):
    regex = re.compile(subject_fnmatch.translate(pattern))

    for value in matching:
        assert regex.match(value) is not None

    for value in nonmatching:
        assert regex.match(value) is None


def test_translate_escapes_regex_metacharacters():
    pattern = "file.+(1).txt"
    regex = re.compile(subject_fnmatch.translate(pattern))

    assert regex.match(pattern) is not None
    assert regex.match("fileX+1.txt") is None


def test_translate_unclosed_character_class():
    regex = re.compile(subject_fnmatch.translate("abc["))
    assert regex.match("abc[") is not None
    assert regex.match("abca") is None


def test_translate_empty_character_class():
    regex = re.compile(subject_fnmatch.translate("[]"))

    assert regex.match("") is None
    assert regex.match("a") is None


def test_translate_negated_empty_character_class():
    regex = re.compile(subject_fnmatch.translate("[!]"))

    assert regex.match("a") is not None
    assert regex.match("b") is not None
    assert regex.match("") is None


def test_translate_closing_bracket_in_character_class():
    regex = re.compile(subject_fnmatch.translate("[]]"))

    assert regex.match("]") is not None
    assert regex.match("a") is None


def test_translate_negated_character_class():
    regex = re.compile(subject_fnmatch.translate("[!a]"))

    assert regex.match("b") is not None
    assert regex.match("a") is None


def test_translate_character_class_with_special_regex_characters():
    regex = re.compile(subject_fnmatch.translate("[.^]"))

    assert regex.match(".") is not None
    assert regex.match("^") is not None
    assert regex.match("a") is None


def test_translate_newline_matching():
    regex = re.compile(subject_fnmatch.translate("*"))

    assert regex.match("a\nb") is not None
    assert regex.match("\n") is not None


def test_translate_requires_full_string_match():
    regex = re.compile(subject_fnmatch.translate("abc"))

    assert regex.match("abc") is not None
    assert regex.match("abcd") is None
    assert regex.match("xabc") is None


def test_translate_star_middle_matching():
    regex = re.compile(subject_fnmatch.translate("a*b*c"))

    assert regex.match("abc") is not None
    assert regex.match("axybzzc") is not None
    assert regex.match("ac") is None
    assert regex.match("abx") is None


def test_translate_consecutive_stars_are_compressed():
    assert subject_fnmatch.translate("*") == subject_fnmatch.translate("**")
    assert subject_fnmatch.translate("a**b") == subject_fnmatch.translate(
        "a*b"
    )


def test_bytes_patterns_are_supported_by_compile_cache():
    assert subject_fnmatch.fnmatchcase(b"file.txt", b"*.txt") is True
    assert subject_fnmatch.fnmatchcase(b"file.csv", b"*.txt") is False
    assert subject_fnmatch.fnmatchcase(b"abc", b"a?c") is True


def test_bytes_patterns_use_latin1_conversion():
    name = bytes([0xE9, 0x61])
    pattern = bytes([0xE9, 0x2A])

    assert subject_fnmatch.fnmatchcase(name, pattern) is True
    assert subject_fnmatch.fnmatchcase(name, b"\xE8*") is False


def test_bytes_and_string_patterns_are_distinct_cache_entries():
    subject_fnmatch._compile_pattern.cache_clear()

    subject_fnmatch.fnmatchcase("abc", "a*")
    first = subject_fnmatch._compile_pattern.cache_info()

    subject_fnmatch.fnmatchcase(b"abc", b"a*")
    second = subject_fnmatch._compile_pattern.cache_info()

    assert first.misses == 1
    assert second.misses == 2
    assert second.currsize == 2


def test_compile_pattern_caches_repeated_patterns():
    subject_fnmatch._compile_pattern.cache_clear()

    subject_fnmatch.fnmatchcase("abc", "a*")
    first = subject_fnmatch._compile_pattern.cache_info()

    subject_fnmatch.fnmatchcase("abcd", "a*")
    second = subject_fnmatch._compile_pattern.cache_info()

    assert first.misses == 1
    assert second.misses == 1
    assert second.hits == 1


def test_compile_pattern_cache_can_be_cleared():
    subject_fnmatch._compile_pattern.cache_clear()

    subject_fnmatch.fnmatchcase("abc", "a*")
    assert subject_fnmatch._compile_pattern.cache_info().misses == 1

    subject_fnmatch._compile_pattern.cache_clear()

    assert subject_fnmatch._compile_pattern.cache_info().currsize == 0
    subject_fnmatch.fnmatchcase("abc", "a*")
    assert subject_fnmatch._compile_pattern.cache_info().misses == 1


def test_compile_pattern_cache_maximum_size():
    assert subject_fnmatch._compile_pattern.cache_info().maxsize == 32768


def test_compile_pattern_typed_cache():
    subject_fnmatch._compile_pattern.cache_clear()

    subject_fnmatch._compile_pattern("a*")
    subject_fnmatch._compile_pattern(b"a*")

    info = subject_fnmatch._compile_pattern.cache_info()

    assert info.misses == 2
    assert info.currsize == 2


def test_compile_pattern_invalid_pattern_type():
    with pytest.raises(TypeError):
        subject_fnmatch._compile_pattern(None)


def test_fnmatchcase_invalid_pattern_type():
    with pytest.raises(TypeError):
        subject_fnmatch.fnmatchcase("abc", None)


def test_fnmatch_invalid_pattern_type():
    with pytest.raises(TypeError):
        subject_fnmatch.fnmatch("abc", None)


def test_filter_invalid_pattern_type():
    with pytest.raises(TypeError):
        subject_fnmatch.filter(["abc"], None)


def test_translate_invalid_pattern_type():
    with pytest.raises(TypeError):
        subject_fnmatch.translate(None)


def test_fnmatchcase_invalid_name_type():
    with pytest.raises(TypeError):
        subject_fnmatch.fnmatchcase(None, "*")


def test_filter_invalid_name_type():
    with pytest.raises(TypeError):
        subject_fnmatch.filter([None], "*")


def test_public_exports():
    assert subject_fnmatch.__all__ == [
        "filter",
        "fnmatch",
        "fnmatchcase",
        "translate",
    ]


def test_internal_translation_helpers_return_expected_parts():
    star = object()
    result = subject_fnmatch._translate("a*b?", star, ".")

    assert result[0] == "a"
    assert result[1] is star
    assert result[2] == "b"
    assert result[3] == "."
    assert len(result) == 4


def test_join_translated_parts_without_stars():
    star = object()

    result = subject_fnmatch._join_translated_parts(["a", "b", "c"], star)

    assert result == r"(?s:abc)\Z"


def test_join_translated_parts_with_trailing_star():
    star = object()

    result = subject_fnmatch._join_translated_parts(["a", star], star)

    assert result == r"(?s:a.*)\Z"


def test_join_translated_parts_with_leading_star():
    star = object()

    result = subject_fnmatch._join_translated_parts([star, "a"], star)

    assert result == r"(?s:.*a)\Z"


def test_join_translated_parts_with_interior_star():
    star = object()

    result = subject_fnmatch._join_translated_parts(
        ["a", star, "b", star, "c"], star
    )

    assert result == r"(?s:a(?>.*?b).*c)\Z"


def test_join_translated_parts_rejects_consecutive_star_tokens():
    star = object()

    with pytest.raises(AssertionError):
        subject_fnmatch._join_translated_parts(
            [star, star, "a"], star
        )