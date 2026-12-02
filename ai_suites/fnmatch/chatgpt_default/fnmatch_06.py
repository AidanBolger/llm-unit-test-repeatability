import re

import pytest

import subject_fnmatch


def test_fnmatch_wildcard_patterns():
    assert subject_fnmatch.fnmatch("file.txt", "*") is True
    assert subject_fnmatch.fnmatch("file.txt", "*.txt") is True
    assert subject_fnmatch.fnmatch("file.txt", "file.*") is True
    assert subject_fnmatch.fnmatch("file.txt", "file.?xt") is True
    assert subject_fnmatch.fnmatch("file.txt", "file.??t") is True
    assert subject_fnmatch.fnmatch("file.txt", "file.tx?") is True
    assert subject_fnmatch.fnmatch("file.txt", "other.txt") is False


def test_fnmatch_question_mark_matches_exactly_one_character():
    assert subject_fnmatch.fnmatch("a", "?") is True
    assert subject_fnmatch.fnmatch("", "?") is False
    assert subject_fnmatch.fnmatch("ab", "?") is False
    assert subject_fnmatch.fnmatch("ab", "??") is True
    assert subject_fnmatch.fnmatch("abc", "a?c") is True
    assert subject_fnmatch.fnmatch("ac", "a?c") is False


def test_fnmatch_star_matches_zero_or_more_characters():
    assert subject_fnmatch.fnmatch("", "*") is True
    assert subject_fnmatch.fnmatch("abc", "*") is True
    assert subject_fnmatch.fnmatch("abc", "a*") is True
    assert subject_fnmatch.fnmatch("abc", "*c") is True
    assert subject_fnmatch.fnmatch("abc", "a*c") is True
    assert subject_fnmatch.fnmatch("abc", "a*d") is False
    assert subject_fnmatch.fnmatch("abc", "a**c") is True
    assert subject_fnmatch.fnmatch("abc", "a***c") is True


def test_fnmatch_star_matches_newlines():
    assert subject_fnmatch.fnmatch("a\nb", "a*b") is True
    assert subject_fnmatch.fnmatch("\n", "?") is True
    assert subject_fnmatch.fnmatch("a\nb", "*") is True


def test_fnmatch_character_classes():
    assert subject_fnmatch.fnmatch("a", "[abc]") is True
    assert subject_fnmatch.fnmatch("b", "[abc]") is True
    assert subject_fnmatch.fnmatch("d", "[abc]") is False
    assert subject_fnmatch.fnmatch("5", "[0-9]") is True
    assert subject_fnmatch.fnmatch("x", "[0-9]") is False
    assert subject_fnmatch.fnmatch("m", "[a-z]") is True
    assert subject_fnmatch.fnmatch("M", "[a-z]") is False


def test_fnmatch_negated_character_classes():
    assert subject_fnmatch.fnmatch("a", "[!b]") is True
    assert subject_fnmatch.fnmatch("b", "[!b]") is False
    assert subject_fnmatch.fnmatch("x", "[!abc]") is True
    assert subject_fnmatch.fnmatch("a", "[!abc]") is False


def test_fnmatch_character_class_edge_cases():
    assert subject_fnmatch.fnmatch("]", "[]]") is True
    assert subject_fnmatch.fnmatch("[", "[") is True
    assert subject_fnmatch.fnmatch("[", "[abc") is False
    assert subject_fnmatch.fnmatch("a", "[]") is False
    assert subject_fnmatch.fnmatch("a", "[!]") is True
    assert subject_fnmatch.fnmatch("]", "[!]") is True
    assert subject_fnmatch.fnmatch("a", "[^a]") is True
    assert subject_fnmatch.fnmatch("^", "[^a]") is False


def test_fnmatch_character_class_special_characters():
    assert subject_fnmatch.fnmatch("\\", "[\\]") is True
    assert subject_fnmatch.fnmatch("&", "[&]") is True
    assert subject_fnmatch.fnmatch("~", "[~]") is True
    assert subject_fnmatch.fnmatch("|", "[|]") is True
    assert subject_fnmatch.fnmatch("-", "[-]") is True
    assert subject_fnmatch.fnmatch("b", "[a-c]") is True
    assert subject_fnmatch.fnmatch("d", "[a-c]") is False


def test_fnmatch_initial_period_is_not_special():
    assert subject_fnmatch.fnmatch(".hidden", "*") is True
    assert subject_fnmatch.fnmatch(".hidden", ".*") is True
    assert subject_fnmatch.fnmatch(".hidden", "?hidden") is True
    assert subject_fnmatch.fnmatch(".hidden", "[.]hidden") is True


def test_fnmatchcase_is_case_sensitive():
    assert subject_fnmatch.fnmatchcase("file.txt", "file.txt") is True
    assert subject_fnmatch.fnmatchcase("FILE.TXT", "file.txt") is False
    assert subject_fnmatch.fnmatchcase("file.txt", "FILE.TXT") is False
    assert subject_fnmatch.fnmatchcase("AbC", "A?C") is True
    assert subject_fnmatch.fnmatchcase("AbC", "a?c") is False


def test_fnmatchcase_does_not_normalize_arguments():
    assert subject_fnmatch.fnmatchcase("A", "[A-Z]") is True
    assert subject_fnmatch.fnmatchcase("a", "[A-Z]") is False


def test_fnmatch_uses_operating_system_case_normalization():
    if subject_fnmatch.os.path is subject_fnmatch.posixpath:
        assert subject_fnmatch.fnmatch("FILE.TXT", "file.txt") is False
    else:
        assert subject_fnmatch.fnmatch("FILE.TXT", "file.txt") is True


def test_filter_returns_only_matching_names():
    names = ["a.txt", "b.py", "c.txt", "d.md"]
    assert subject_fnmatch.filter(names, "*.txt") == ["a.txt", "c.txt"]


def test_filter_preserves_order_and_duplicates():
    names = ["a.txt", "b.txt", "a.txt", "c.py", "b.txt"]
    assert subject_fnmatch.filter(names, "*.txt") == [
        "a.txt",
        "b.txt",
        "a.txt",
        "b.txt",
    ]


def test_filter_accepts_any_iterable():
    names = (name for name in ["a.py", "b.txt", "c.py"])
    assert subject_fnmatch.filter(names, "*.py") == ["a.py", "c.py"]


def test_filter_with_empty_iterable():
    assert subject_fnmatch.filter([], "*") == []


def test_filter_with_no_matches():
    assert subject_fnmatch.filter(["a.py", "b.py"], "*.txt") == []


def test_filter_with_case_normalization():
    names = ["FILE.TXT", "file.txt"]
    result = subject_fnmatch.filter(names, "*.txt")

    if subject_fnmatch.os.path is subject_fnmatch.posixpath:
        assert result == ["file.txt"]
    else:
        assert result == names


def test_translate_returns_regular_expression_string():
    result = subject_fnmatch.translate("*.txt")
    assert isinstance(result, str)
    assert re.fullmatch(result, "file.txt") is not None
    assert re.fullmatch(result, "file.py") is None


def test_translate_anchors_expression_to_entire_string():
    regex = re.compile(subject_fnmatch.translate("file"))
    assert regex.match("file") is not None
    assert regex.match("file.txt") is None
    assert regex.match("prefixfile") is None


def test_translate_escapes_regular_expression_metacharacters():
    pattern = "a.b+c(d)$^{}"
    regex = re.compile(subject_fnmatch.translate(pattern))

    assert regex.match(pattern) is not None
    assert regex.match("axb+c(d)$^{}") is None


def test_translate_question_mark_and_star():
    regex = re.compile(subject_fnmatch.translate("a?c*"))

    assert regex.match("abc") is not None
    assert regex.match("axc") is not None
    assert regex.match("axcdef") is not None
    assert regex.match("ac") is None


def test_translate_compresses_consecutive_stars():
    assert subject_fnmatch.translate("a**b") == subject_fnmatch.translate("a*b")
    assert subject_fnmatch.translate("***") == subject_fnmatch.translate("*")


def test_translate_uses_dotall_and_end_anchor():
    regex = re.compile(subject_fnmatch.translate("*"))

    assert regex.match("a\nb") is not None
    assert regex.match("abc") is not None
    assert regex.match("") is not None
    assert regex.match("abc\n") is None


def test_translate_unclosed_character_class():
    regex = re.compile(subject_fnmatch.translate("[abc"))

    assert regex.match("[abc") is not None
    assert regex.match("a") is None


def test_translate_empty_character_class():
    regex = re.compile(subject_fnmatch.translate("[]"))

    assert regex.match("a") is None
    assert regex.match("[]") is None


def test_translate_negated_empty_character_class():
    regex = re.compile(subject_fnmatch.translate("[!]"))

    assert regex.match("a") is not None
    assert regex.match("]") is not None
    assert regex.match("") is None


def test_translate_character_ranges():
    regex = re.compile(subject_fnmatch.translate("[a-z]"))

    assert regex.match("a") is not None
    assert regex.match("m") is not None
    assert regex.match("z") is not None
    assert regex.match("A") is None


def test_translate_invalid_range_is_handled():
    regex = re.compile(subject_fnmatch.translate("[z-a]"))

    assert regex.match("z") is None
    assert regex.match("a") is None


def test_translate_escapes_set_operation_characters():
    for character in "&~|":
        regex = re.compile(subject_fnmatch.translate(f"[{character}]"))
        assert regex.match(character) is not None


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


def test_bytes_patterns_are_supported_by_compiled_pattern_cache():
    assert subject_fnmatch._compile_pattern(b"*.txt")(b"file.txt") is not None
    assert subject_fnmatch._compile_pattern(b"*.txt")(b"file.py") is None


def test_bytes_patterns_preserve_latin1_characters():
    pattern = b"caf\xe9.*"
    match = subject_fnmatch._compile_pattern(pattern)

    assert match(b"caf\xe9.txt") is not None
    assert match(b"cafe.txt") is None


def test_compile_pattern_cache_returns_reusable_matcher():
    subject_fnmatch._compile_pattern.cache_clear()

    first = subject_fnmatch._compile_pattern("*.txt")
    second = subject_fnmatch._compile_pattern("*.txt")

    assert first is second
    assert first("file.txt") is not None

    info = subject_fnmatch._compile_pattern.cache_info()
    assert info.hits == 1
    assert info.misses == 1


def test_compile_pattern_cache_distinguishes_string_and_bytes():
    subject_fnmatch._compile_pattern.cache_clear()

    string_match = subject_fnmatch._compile_pattern("*.txt")
    bytes_match = subject_fnmatch._compile_pattern(b"*.txt")

    assert string_match("file.txt") is not None
    assert bytes_match(b"file.txt") is not None
    assert string_match is not bytes_match


def test_compile_pattern_cache_clear_resets_statistics():
    subject_fnmatch._compile_pattern.cache_clear()

    subject_fnmatch._compile_pattern("*.txt")
    subject_fnmatch._compile_pattern("*.txt")

    subject_fnmatch._compile_pattern.cache_clear()
    info = subject_fnmatch._compile_pattern.cache_info()

    assert info.hits == 0
    assert info.misses == 0
    assert info.currsize == 0


def test_compile_pattern_rejects_invalid_regex_generated_from_pattern():
    with pytest.raises(re.error):
        subject_fnmatch._compile_pattern("[z-a]")


def test_fnmatch_rejects_incompatible_argument_types():
    with pytest.raises(TypeError):
        subject_fnmatch.fnmatch(b"file.txt", "*.txt")

    with pytest.raises(TypeError):
        subject_fnmatch.fnmatch("file.txt", b"*.txt")


def test_fnmatchcase_rejects_incompatible_argument_types():
    with pytest.raises(TypeError):
        subject_fnmatch.fnmatchcase(b"file.txt", "*.txt")

    with pytest.raises(TypeError):
        subject_fnmatch.fnmatchcase("file.txt", b"*.txt")


def test_filter_rejects_incompatible_argument_types():
    with pytest.raises(TypeError):
        subject_fnmatch.filter(["file.txt"], b"*.txt")


def test_filter_rejects_bytes_names_with_string_pattern():
    with pytest.raises(TypeError):
        subject_fnmatch.filter([b"file.txt"], "*.txt")


def test_bytes_pattern_with_string_name_raises_type_error():
    with pytest.raises(TypeError):
        subject_fnmatch.fnmatchcase("file.txt", b"*.txt")


def test_bytes_pattern_with_bytes_name_through_compiled_matcher():
    match = subject_fnmatch._compile_pattern(b"*.txt")

    assert match(b"file.txt") is not None
    assert match(b"file.py") is None


def test_translate_rejects_bytes_patterns():
    with pytest.raises(TypeError):
        subject_fnmatch.translate(b"*.txt")


def test_translate_rejects_non_string_patterns():
    with pytest.raises(TypeError):
        subject_fnmatch.translate(None)

    with pytest.raises(TypeError):
        subject_fnmatch.translate(123)


def test_fnmatch_rejects_non_string_arguments():
    with pytest.raises(TypeError):
        subject_fnmatch.fnmatch(None, "*.txt")

    with pytest.raises(TypeError):
        subject_fnmatch.fnmatch("file.txt", None)


def test_fnmatchcase_rejects_non_string_arguments():
    with pytest.raises(TypeError):
        subject_fnmatch.fnmatchcase(None, "*.txt")

    with pytest.raises(TypeError):
        subject_fnmatch.fnmatchcase("file.txt", None)


def test_filter_rejects_non_iterable_names():
    with pytest.raises(TypeError):
        subject_fnmatch.filter(None, "*.txt")