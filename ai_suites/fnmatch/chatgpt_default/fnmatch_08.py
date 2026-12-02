import os
import re
import pytest

import subject_fnmatch


def test_fnmatch_matches_all_characters():
    assert subject_fnmatch.fnmatch("file.txt", "*")
    assert subject_fnmatch.fnmatch("", "*")
    assert subject_fnmatch.fnmatch(".hidden", "*")


def test_fnmatch_question_mark_matches_one_character():
    assert subject_fnmatch.fnmatch("a", "?")
    assert subject_fnmatch.fnmatch("abc", "???")
    assert not subject_fnmatch.fnmatch("", "?")
    assert not subject_fnmatch.fnmatch("ab", "?")


def test_fnmatch_character_classes():
    assert subject_fnmatch.fnmatch("a", "[abc]")
    assert subject_fnmatch.fnmatch("b", "[abc]")
    assert not subject_fnmatch.fnmatch("d", "[abc]")
    assert subject_fnmatch.fnmatch("5", "[0-9]")
    assert subject_fnmatch.fnmatch("m", "[a-z]")


def test_fnmatch_negated_character_classes():
    assert subject_fnmatch.fnmatch("d", "[!abc]")
    assert not subject_fnmatch.fnmatch("a", "[!abc]")
    assert not subject_fnmatch.fnmatch("", "[!abc]")


def test_fnmatch_combines_wildcards_and_literals():
    assert subject_fnmatch.fnmatch("report.txt", "*.txt")
    assert subject_fnmatch.fnmatch("file1.txt", "file?.txt")
    assert subject_fnmatch.fnmatch("abc123xyz", "abc*xyz")
    assert subject_fnmatch.fnmatch("abc123xyz", "a*c*x*z")
    assert not subject_fnmatch.fnmatch("report.pdf", "*.txt")


def test_fnmatch_consecutive_stars():
    assert subject_fnmatch.fnmatch("anything", "**")
    assert subject_fnmatch.fnmatch("abc", "a***c")
    assert subject_fnmatch.fnmatch("abc", "a*c")


def test_fnmatch_initial_period_is_not_special():
    assert subject_fnmatch.fnmatch(".hidden", "*")
    assert subject_fnmatch.fnmatch(".config", ".*")
    assert subject_fnmatch.fnmatch(".hidden", "?hidden")


def test_fnmatch_case_normalization():
    expected = os.path.normcase("FILE.TXT") == os.path.normcase("file.txt")
    assert subject_fnmatch.fnmatch("FILE.TXT", "file.txt") is expected


def test_fnmatchcase_preserves_case():
    assert subject_fnmatch.fnmatchcase("file.txt", "file.txt")
    assert not subject_fnmatch.fnmatchcase("FILE.TXT", "file.txt")
    assert not subject_fnmatch.fnmatchcase("file.txt", "FILE.TXT")


def test_fnmatchcase_matches_without_case_normalization():
    assert subject_fnmatch.fnmatchcase("ABC", "[A-Z][A-Z][A-Z]")
    assert not subject_fnmatch.fnmatchcase("abc", "[A-Z][A-Z][A-Z]")


def test_filter_returns_only_matching_names():
    names = ["a.txt", "b.txt", "c.pdf", "notes.txt"]
    assert subject_fnmatch.filter(names, "*.txt") == [
        "a.txt",
        "b.txt",
        "notes.txt",
    ]


def test_filter_preserves_order_and_duplicates():
    names = ["b.txt", "a.txt", "b.txt", "c.pdf", "a.txt"]
    assert subject_fnmatch.filter(names, "*.txt") == [
        "b.txt",
        "a.txt",
        "b.txt",
        "a.txt",
    ]


def test_filter_accepts_generators():
    names = (name for name in ["a.py", "b.txt", "c.py"])
    assert subject_fnmatch.filter(names, "*.py") == ["a.py", "c.py"]


def test_filter_empty_iterable():
    assert subject_fnmatch.filter([], "*.txt") == []


def test_filter_no_matches():
    assert subject_fnmatch.filter(["a.py", "b.py"], "*.txt") == []


def test_translate_returns_regular_expression_string():
    result = subject_fnmatch.translate("*.txt")
    assert isinstance(result, str)
    assert re.compile(result).match("report.txt") is not None
    assert re.compile(result).match("report.pdf") is None


def test_translate_anchors_entire_filename():
    regex = re.compile(subject_fnmatch.translate("file"))
    assert regex.match("file") is not None
    assert regex.match("file.txt") is None
    assert regex.match("xfile") is None


def test_translate_question_mark():
    regex = re.compile(subject_fnmatch.translate("a?c"))
    assert regex.match("abc") is not None
    assert regex.match("a-c") is not None
    assert regex.match("ac") is None
    assert regex.match("abbc") is None


def test_translate_character_ranges():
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


def test_translate_unclosed_character_class():
    regex = re.compile(subject_fnmatch.translate("[abc"))
    assert regex.match("[abc") is not None
    assert regex.match("abc") is None


def test_translate_literal_special_characters():
    pattern = "file.txt"
    regex = re.compile(subject_fnmatch.translate(pattern))
    assert regex.match("file.txt") is not None
    assert regex.match("fileXtxt") is None


def test_translate_empty_pattern():
    regex = re.compile(subject_fnmatch.translate(""))
    assert regex.match("") is not None
    assert regex.match("a") is None


def test_translate_empty_character_class():
    regex = re.compile(subject_fnmatch.translate("[]"))
    assert regex.match("") is None
    assert regex.match("a") is None


def test_translate_negated_empty_character_class():
    regex = re.compile(subject_fnmatch.translate("[!]"))
    assert regex.match("a") is not None
    assert regex.match("b") is not None
    assert regex.match("") is None


def test_translate_character_class_containing_closing_bracket():
    regex = re.compile(subject_fnmatch.translate("[]a]"))
    assert regex.match("]") is not None
    assert regex.match("a") is not None
    assert regex.match("b") is None


def test_translate_escapes_regex_metacharacters():
    pattern = "a.b+c"
    regex = re.compile(subject_fnmatch.translate(pattern))
    assert regex.match("a.b+c") is not None
    assert regex.match("axb+c") is None
    assert regex.match("a.bbc") is None


def test_translate_matches_newlines_with_star():
    assert subject_fnmatch.fnmatchcase("a\nb", "a*b")


def test_translate_matches_newlines_with_question_mark():
    assert subject_fnmatch.fnmatchcase("a\nb", "a?b")


def test_translate_star_matches_empty_string():
    assert subject_fnmatch.fnmatchcase("", "*")
    assert subject_fnmatch.fnmatchcase("a", "*")


def test_translate_star_matches_arbitrary_length():
    assert subject_fnmatch.fnmatchcase("a" + "b" * 100 + "c", "a*c")


def test_translate_multiple_fixed_segments():
    assert subject_fnmatch.fnmatchcase("abcde", "a*c*e")
    assert subject_fnmatch.fnmatchcase("aXXcYYe", "a*c*e")
    assert not subject_fnmatch.fnmatchcase("aXXdYYe", "a*c*e")


def test_translate_set_operation_characters_are_escaped():
    for character in "&~|":
        pattern = f"[{character}]"
        assert subject_fnmatch.fnmatchcase(character, pattern)


def test_translate_caret_at_start_of_character_class():
    assert subject_fnmatch.fnmatchcase("^", "[^a]")
    assert not subject_fnmatch.fnmatchcase("a", "[^a]")


def test_translate_backslash_in_character_class():
    assert subject_fnmatch.fnmatchcase("\\", "[\\]")
    assert subject_fnmatch.fnmatchcase("a", "[a\\]")


def test_fnmatch_rejects_incompatible_argument_types():
    with pytest.raises(TypeError):
        subject_fnmatch.fnmatch("file.txt", b"*.txt")


def test_fnmatchcase_rejects_incompatible_argument_types():
    with pytest.raises(TypeError):
        subject_fnmatch.fnmatchcase("file.txt", b"*.txt")


def test_translate_rejects_non_string_pattern():
    with pytest.raises(TypeError):
        subject_fnmatch.translate(None)


def test_filter_rejects_non_iterable_names():
    with pytest.raises(TypeError):
        subject_fnmatch.filter(None, "*.txt")


def test_filter_rejects_incompatible_pattern_type():
    with pytest.raises(TypeError):
        subject_fnmatch.filter(["file.txt"], b"*.txt")


def test_fnmatch_bytes_arguments():
    assert subject_fnmatch.fnmatch(b"file.txt", b"*.txt")
    assert not subject_fnmatch.fnmatch(b"file.pdf", b"*.txt")


def test_fnmatchcase_bytes_arguments():
    assert subject_fnmatch.fnmatchcase(b"file.txt", b"*.txt")
    assert not subject_fnmatch.fnmatchcase(b"file.pdf", b"*.txt")


def test_filter_bytes_arguments():
    names = [b"a.txt", b"b.pdf", b"c.txt"]
    assert subject_fnmatch.filter(names, b"*.txt") == [
        b"a.txt",
        b"c.txt",
    ]


def test_bytes_and_string_patterns_use_separate_cache_entries():
    subject_fnmatch._compile_pattern.cache_clear()
    try:
        subject_fnmatch.fnmatchcase("file.txt", "*.txt")
        subject_fnmatch.fnmatchcase(b"file.txt", b"*.txt")
        info = subject_fnmatch._compile_pattern.cache_info()
        assert info.misses == 2
        assert info.currsize == 2
    finally:
        subject_fnmatch._compile_pattern.cache_clear()


def test_compile_pattern_uses_lru_cache():
    subject_fnmatch._compile_pattern.cache_clear()
    try:
        subject_fnmatch.fnmatchcase("a.txt", "*.txt")
        first = subject_fnmatch._compile_pattern.cache_info()
        assert first.misses == 1
        assert first.hits == 0

        subject_fnmatch.fnmatchcase("b.txt", "*.txt")
        second = subject_fnmatch._compile_pattern.cache_info()
        assert second.misses == 1
        assert second.hits == 1
    finally:
        subject_fnmatch._compile_pattern.cache_clear()


def test_compile_pattern_cache_distinguishes_typed_arguments():
    subject_fnmatch._compile_pattern.cache_clear()
    try:
        subject_fnmatch._compile_pattern("*.txt")
        subject_fnmatch._compile_pattern(b"*.txt")
        info = subject_fnmatch._compile_pattern.cache_info()
        assert info.misses == 2
        assert info.currsize == 2
    finally:
        subject_fnmatch._compile_pattern.cache_clear()


def test_compile_pattern_cache_clear_resets_statistics():
    subject_fnmatch._compile_pattern.cache_clear()
    subject_fnmatch.fnmatchcase("a", "*")
    assert subject_fnmatch._compile_pattern.cache_info().currsize == 1

    subject_fnmatch._compile_pattern.cache_clear()
    info = subject_fnmatch._compile_pattern.cache_info()
    assert info.currsize == 0
    assert info.hits == 0
    assert info.misses == 0


def test_compile_pattern_invalid_regex_raises_error():
    with pytest.raises(re.error):
        subject_fnmatch._compile_pattern("[")