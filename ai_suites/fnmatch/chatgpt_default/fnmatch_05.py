import os
import re

import pytest

import subject_fnmatch


def test_fnmatch_matches_shell_patterns():
    assert subject_fnmatch.fnmatch("file.txt", "*.txt")
    assert subject_fnmatch.fnmatch("file.txt", "file.?xt")
    assert subject_fnmatch.fnmatch("file.txt", "file[.]txt")
    assert subject_fnmatch.fnmatch("file.txt", "file[!a]txt") is False
    assert subject_fnmatch.fnmatch("anything", "*")
    assert subject_fnmatch.fnmatch("", "*")
    assert subject_fnmatch.fnmatch("", "") 


@pytest.mark.parametrize(
    ("name", "pattern", "expected"),
    [
        ("abc", "abc", True),
        ("abc", "abd", False),
        ("abc", "a?c", True),
        ("abc", "a??", True),
        ("abc", "a?", False),
        ("abc", "*", True),
        ("", "?", False),
        ("a", "?", True),
        ("", "", True),
        ("abc", "a*c", True),
        ("abc", "a*d", False),
        ("abc", "a**c", True),
        ("abc", "***", True),
        ("abc", "b*", False),
        ("abc", "*b*", True),
        ("abc", "a*c*", True),
        ("abc", "*a*b*c*", True),
        ("abc", "*c*b*a*", False),
    ],
)
def test_fnmatchcase_basic_patterns(name, pattern, expected):
    assert subject_fnmatch.fnmatchcase(name, pattern) is expected


@pytest.mark.parametrize(
    ("name", "pattern", "expected"),
    [
        ("file.txt", "*.txt", True),
        ("file.txt", "*.TXT", False),
        ("FILE.TXT", "*.txt", False),
        ("abc", "[abc]", False),
        ("a", "[abc]", True),
        ("b", "[abc]", True),
        ("c", "[abc]", True),
        ("d", "[abc]", False),
        ("a", "[!b]", True),
        ("b", "[!b]", False),
        ("a", "[!]", True),
        ("", "[!]", False),
        ("x", "[]", False),
        ("[", "[", False),
        ("[", "[[]", True),
        ("]", "[]]", True),
        ("a", "[a-z]", True),
        ("m", "[a-z]", True),
        ("z", "[a-z]", True),
        ("A", "[a-z]", False),
        ("5", "[0-9]", True),
        ("-", "[-]", True),
    ],
)
def test_fnmatchcase_character_classes(name, pattern, expected):
    assert subject_fnmatch.fnmatchcase(name, pattern) is expected


def test_fnmatch_and_fnmatchcase_case_normalization():
    if os.path.normcase("A") == os.path.normcase("a"):
        assert subject_fnmatch.fnmatch("FILE.TXT", "*.txt")
        assert subject_fnmatch.fnmatchcase("FILE.TXT", "*.txt") is False
    else:
        assert subject_fnmatch.fnmatch("FILE.TXT", "*.txt") is False
        assert subject_fnmatch.fnmatchcase("FILE.TXT", "*.txt") is False


def test_fnmatch_initial_period_is_not_special():
    assert subject_fnmatch.fnmatchcase(".hidden", "*")
    assert subject_fnmatch.fnmatchcase(".hidden", ".*")
    assert subject_fnmatch.fnmatchcase(".hidden", "?hidden")
    assert subject_fnmatch.fnmatchcase(".hidden", "[.]hidden")


def test_fnmatchcase_matches_newlines():
    assert subject_fnmatch.fnmatchcase("a\nb", "a?b")
    assert subject_fnmatch.fnmatchcase("a\nb", "a*b")
    assert subject_fnmatch.fnmatchcase("\n", "?")


def test_fnmatchcase_requires_entire_string_match():
    assert subject_fnmatch.fnmatchcase("abc", "abc")
    assert not subject_fnmatch.fnmatchcase("xabc", "abc")
    assert not subject_fnmatch.fnmatchcase("abcx", "abc")
    assert not subject_fnmatch.fnmatchcase("abcd", "abc")


def test_filter_returns_matching_names_in_original_order():
    names = ["a.txt", "b.py", "c.txt", "d.txt", "e.py"]
    assert subject_fnmatch.filter(names, "*.txt") == [
        "a.txt",
        "c.txt",
        "d.txt",
    ]


def test_filter_preserves_duplicates():
    names = ["a.txt", "a.txt", "b.py", "a.txt"]
    assert subject_fnmatch.filter(names, "*.txt") == [
        "a.txt",
        "a.txt",
        "a.txt",
    ]


def test_filter_accepts_generators():
    names = (name for name in ["a.py", "b.txt", "c.py"])
    assert subject_fnmatch.filter(names, "*.py") == ["a.py", "c.py"]


def test_filter_empty_iterable():
    assert subject_fnmatch.filter([], "*") == []


def test_filter_no_matches():
    assert subject_fnmatch.filter(["a.py", "b.py"], "*.txt") == []


def test_filter_does_not_modify_input_list():
    names = ["a.txt", "b.py", "c.txt"]
    original = names.copy()

    result = subject_fnmatch.filter(names, "*.txt")

    assert result == ["a.txt", "c.txt"]
    assert names == original


def test_filter_uses_case_normalization():
    names = ["FILE.TXT", "file.txt", "other.py"]

    if os.path.normcase("A") == os.path.normcase("a"):
        assert subject_fnmatch.filter(names, "*.txt") == [
            "FILE.TXT",
            "file.txt",
        ]
    else:
        assert subject_fnmatch.filter(names, "*.txt") == ["file.txt"]


def test_translate_returns_string():
    result = subject_fnmatch.translate("*.txt")

    assert isinstance(result, str)
    assert result.startswith("(?s:")
    assert result.endswith(r")\Z")


@pytest.mark.parametrize(
    ("pattern", "examples"),
    [
        ("*", ["", "a", "abc", "a\nb"]),
        ("?", ["a", "\n"]),
        ("abc", ["abc"]),
        ("a*b", ["ab", "axb", "axyzb"]),
        ("a?b", ["acb", "a\nb"]),
        ("[abc]", ["a", "b", "c"]),
        ("[!abc]", ["x", "1"]),
        ("[0-9]", ["0", "5", "9"]),
        ("[a-z]", ["a", "m", "z"]),
        ("[[]", ["["]),
        ("[]]", ["]"]),
    ],
)
def test_translated_regex_matches_expected_examples(pattern, examples):
    regex = re.compile(subject_fnmatch.translate(pattern))

    for example in examples:
        assert regex.match(example) is not None, (pattern, example)


@pytest.mark.parametrize(
    ("pattern", "nonmatches"),
    [
        ("*", []),
        ("?", ["", "ab"]),
        ("abc", ["", "ab", "abcd", "xabc"]),
        ("a*b", ["a", "ba", "ac"]),
        ("a?b", ["ab", "acbd"]),
        ("[abc]", ["d", "ab", ""]),
        ("[!abc]", ["a", "b", "c", ""]),
        ("[0-9]", ["a", "10", ""]),
        ("[a-z]", ["A", "0", ""]),
    ],
)
def test_translated_regex_rejects_nonmatches(pattern, nonmatches):
    regex = re.compile(subject_fnmatch.translate(pattern))

    for example in nonmatches:
        assert regex.match(example) is None, (pattern, example)


def test_translate_escapes_regular_expression_metacharacters():
    metacharacters = r".^$+{}()|\\"
    translated = subject_fnmatch.translate(metacharacters)

    regex = re.compile(translated)

    assert regex.match(metacharacters) is not None
    assert regex.match("anything") is None


def test_translate_escapes_literal_question_mark_and_star_behavior():
    assert subject_fnmatch.fnmatchcase("?", "[?]")
    assert subject_fnmatch.fnmatchcase("*", "[*]")


def test_translate_unclosed_character_class_treats_opening_bracket_literally():
    assert subject_fnmatch.fnmatchcase("[abc", "[abc")
    assert subject_fnmatch.fnmatchcase("[", "[")
    assert not subject_fnmatch.fnmatchcase("a", "[abc")


def test_translate_empty_character_class_never_matches():
    assert not subject_fnmatch.fnmatchcase("", "[]")
    assert not subject_fnmatch.fnmatchcase("a", "[]")


def test_translate_negated_empty_character_class_matches_any_character():
    assert subject_fnmatch.fnmatchcase("a", "[!]")
    assert subject_fnmatch.fnmatchcase("]", "[!]")
    assert not subject_fnmatch.fnmatchcase("", "[!]")


def test_translate_character_class_with_initial_closing_bracket():
    assert subject_fnmatch.fnmatchcase("]", "[]]")
    assert subject_fnmatch.fnmatchcase("a", "[]a]")
    assert not subject_fnmatch.fnmatchcase("b", "[]a]")


def test_translate_character_class_with_backslash():
    assert subject_fnmatch.fnmatchcase("\\", "[\\]")
    assert subject_fnmatch.fnmatchcase("a", r"[a\\]")


def test_translate_character_class_with_regex_set_operations():
    for character in "&~|":
        assert subject_fnmatch.fnmatchcase(character, "[" + character + "]")


def test_translate_character_class_with_special_leading_characters():
    assert subject_fnmatch.fnmatchcase("^", "[^]")
    assert subject_fnmatch.fnmatchcase("[", "[[]")


def test_translate_consecutive_stars_are_compressed_semantically():
    assert subject_fnmatch.fnmatchcase("abcdef", "a***f")
    assert subject_fnmatch.fnmatchcase("abcdef", "******")
    assert subject_fnmatch.fnmatchcase("", "***")


def test_translate_star_fixed_segments():
    assert subject_fnmatch.fnmatchcase("abc", "*b*")
    assert subject_fnmatch.fnmatchcase("abc", "*a*c")
    assert subject_fnmatch.fnmatchcase("abc", "a*c")
    assert not subject_fnmatch.fnmatchcase("abc", "*c*a")


def test_translate_can_be_combined_into_alternation():
    combined = (
        subject_fnmatch.translate("*.txt")
        + "|"
        + subject_fnmatch.translate("*.py")
    )
    regex = re.compile(combined)

    assert regex.match("file.txt") is not None
    assert regex.match("file.py") is not None
    assert regex.match("file.md") is None


def test_fnmatchcase_bytes_patterns():
    assert subject_fnmatch.fnmatchcase(b"file.txt", b"*.txt")
    assert subject_fnmatch.fnmatchcase(b"abc", b"a?c")
    assert not subject_fnmatch.fnmatchcase(b"file.txt", b"*.py")


def test_fnmatchcase_bytes_pattern_matches_non_ascii_bytes():
    assert subject_fnmatch.fnmatchcase(b"\xff", b"?")
    assert subject_fnmatch.fnmatchcase(b"\xe9.txt", b"*.txt")


def test_fnmatchcase_distinguishes_bytes_and_string_patterns_in_cache():
    assert subject_fnmatch.fnmatchcase("abc", "a*")
    assert subject_fnmatch.fnmatchcase(b"abc", b"a*")


def test_fnmatchcase_rejects_mixed_string_and_bytes_arguments():
    with pytest.raises(TypeError):
        subject_fnmatch.fnmatchcase("abc", b"a*")

    with pytest.raises(TypeError):
        subject_fnmatch.fnmatchcase(b"abc", "a*")


def test_fnmatch_rejects_mixed_string_and_bytes_arguments():
    with pytest.raises(TypeError):
        subject_fnmatch.fnmatch("abc", b"a*")

    with pytest.raises(TypeError):
        subject_fnmatch.fnmatch(b"abc", "a*")


def test_filter_rejects_bytes_names_with_string_pattern():
    with pytest.raises(TypeError):
        subject_fnmatch.filter([b"a.txt"], "*.txt")


def test_filter_rejects_string_names_with_bytes_pattern():
    with pytest.raises(TypeError):
        subject_fnmatch.filter(["a.txt"], b"*.txt")


def test_invalid_regex_character_class_range_raises_error():
    with pytest.raises(re.error):
        subject_fnmatch.fnmatchcase("a", "[z-a]")


def test_fnmatch_rejects_non_string_arguments():
    with pytest.raises(TypeError):
        subject_fnmatch.fnmatch(None, "*")

    with pytest.raises(TypeError):
        subject_fnmatch.fnmatch("abc", None)


def test_fnmatchcase_rejects_non_string_arguments():
    with pytest.raises(TypeError):
        subject_fnmatch.fnmatchcase(None, "*")

    with pytest.raises(TypeError):
        subject_fnmatch.fnmatchcase("abc", None)


def test_filter_rejects_non_iterable_names():
    with pytest.raises(TypeError):
        subject_fnmatch.filter(None, "*")


def test_filter_rejects_invalid_pattern():
    with pytest.raises(TypeError):
        subject_fnmatch.filter(["a.txt"], None)


def test_compiled_pattern_cache_reuses_equivalent_calls():
    subject_fnmatch._compile_pattern.cache_clear()

    try:
        subject_fnmatch.fnmatchcase("a.txt", "*.txt")
        first = subject_fnmatch._compile_pattern.cache_info()

        subject_fnmatch.fnmatchcase("b.txt", "*.txt")
        second = subject_fnmatch._compile_pattern.cache_info()

        assert first.misses == 1
        assert second.hits == 1
        assert second.misses == 1
    finally:
        subject_fnmatch._compile_pattern.cache_clear()


def test_compiled_pattern_cache_distinguishes_string_and_bytes():
    subject_fnmatch._compile_pattern.cache_clear()

    try:
        subject_fnmatch.fnmatchcase("abc", "*")
        subject_fnmatch.fnmatchcase(b"abc", b"*")

        info = subject_fnmatch._compile_pattern.cache_info()

        assert info.misses == 2
        assert info.currsize == 2
    finally:
        subject_fnmatch._compile_pattern.cache_clear()


def test_compiled_pattern_cache_has_expected_maximum_size():
    info = subject_fnmatch._compile_pattern.cache_info()

    assert info.maxsize == 32768


def test_public_exports():
    assert subject_fnmatch.__all__ == [
        "filter",
        "fnmatch",
        "fnmatchcase",
        "translate",
    ]
    assert callable(subject_fnmatch.filter)
    assert callable(subject_fnmatch.fnmatch)
    assert callable(subject_fnmatch.fnmatchcase)
    assert callable(subject_fnmatch.translate)