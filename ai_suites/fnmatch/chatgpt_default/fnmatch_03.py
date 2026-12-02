import re
import os
import pytest

import subject_fnmatch


def test_fnmatch_star_matches_anything():
    assert subject_fnmatch.fnmatch("file.txt", "*")
    assert subject_fnmatch.fnmatch("", "*")
    assert subject_fnmatch.fnmatch("anything", "*")


def test_fnmatch_star_matches_zero_or_more_characters():
    assert subject_fnmatch.fnmatch("filename.txt", "file*")
    assert subject_fnmatch.fnmatch("file", "file*")
    assert subject_fnmatch.fnmatch("file123.txt", "file*.txt")
    assert not subject_fnmatch.fnmatch("otherfile.txt", "file*")


def test_fnmatch_consecutive_stars():
    assert subject_fnmatch.fnmatch("abcdef", "a***f")
    assert subject_fnmatch.fnmatch("abcdef", "***")
    assert subject_fnmatch.fnmatch("", "***")


def test_fnmatch_question_mark_matches_one_character():
    assert subject_fnmatch.fnmatch("a", "?")
    assert subject_fnmatch.fnmatch("abc", "a?c")
    assert not subject_fnmatch.fnmatch("", "?")
    assert not subject_fnmatch.fnmatch("ab", "a?c")
    assert not subject_fnmatch.fnmatch("abcd", "a?c")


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
    assert not subject_fnmatch.fnmatch("m", "[!a-z]")


def test_fnmatch_initial_period_is_not_special():
    assert subject_fnmatch.fnmatch(".hidden", "*")
    assert subject_fnmatch.fnmatch(".hidden", ".*")
    assert subject_fnmatch.fnmatch(".hidden", "?hidden")


def test_fnmatch_literal_characters():
    assert subject_fnmatch.fnmatch("file.txt", "file.txt")
    assert not subject_fnmatch.fnmatch("filextxt", "file.txt")
    assert subject_fnmatch.fnmatch("a+b", "a+b")
    assert subject_fnmatch.fnmatch("a(b)", "a(b)")


def test_fnmatch_matches_entire_filename():
    assert subject_fnmatch.fnmatch("file.txt", "*.txt")
    assert not subject_fnmatch.fnmatch("file.txt.bak", "*.txt")
    assert not subject_fnmatch.fnmatch("prefix_file.txt", "file.txt")


def test_fnmatchcase_is_case_sensitive():
    assert subject_fnmatch.fnmatchcase("file.txt", "*.txt")
    assert not subject_fnmatch.fnmatchcase("FILE.TXT", "*.txt")
    assert not subject_fnmatch.fnmatchcase("file.txt", "*.TXT")


def test_fnmatch_uses_platform_case_normalization():
    if os.path.normcase("A") == "a":
        assert subject_fnmatch.fnmatch("FILE.TXT", "*.txt")
        assert subject_fnmatch.fnmatch("file.txt", "*.TXT")
    else:
        assert subject_fnmatch.fnmatch("FILE.TXT", "*.txt") is False
        assert subject_fnmatch.fnmatch("file.txt", "*.TXT") is False


def test_fnmatchcase_does_not_normalize_case():
    assert subject_fnmatch.fnmatchcase("ABC", "ABC")
    assert not subject_fnmatch.fnmatchcase("ABC", "abc")


def test_filter_returns_matching_names_in_original_order():
    names = ["a.txt", "b.py", "c.txt", "d.md", "e.txt"]
    assert subject_fnmatch.filter(names, "*.txt") == [
        "a.txt",
        "c.txt",
        "e.txt",
    ]


def test_filter_returns_empty_list_when_nothing_matches():
    assert subject_fnmatch.filter(["a.py", "b.md"], "*.txt") == []


def test_filter_accepts_empty_iterable():
    assert subject_fnmatch.filter([], "*") == []


def test_filter_accepts_generator():
    names = (name for name in ["a.txt", "b.py", "c.txt"])
    assert subject_fnmatch.filter(names, "*.txt") == ["a.txt", "c.txt"]


def test_filter_preserves_original_name_values():
    names = ["A.TXT", "b.txt"]
    result = subject_fnmatch.filter(names, "*.txt")
    if os.path.normcase("A.TXT") == "a.txt":
        assert result == ["A.TXT", "b.txt"]
    else:
        assert result == ["b.txt"]


def test_translate_returns_regex_string():
    result = subject_fnmatch.translate("*.txt")
    assert isinstance(result, str)
    assert re.compile(result).fullmatch("file.txt")
    assert not re.compile(result).fullmatch("file.py")


def test_translate_anchors_pattern_to_entire_string():
    regex = re.compile(subject_fnmatch.translate("abc"))
    assert regex.fullmatch("abc")
    assert not regex.fullmatch("xabc")
    assert not regex.fullmatch("abcx")


def test_translate_question_mark():
    regex = re.compile(subject_fnmatch.translate("a?c"))
    assert regex.fullmatch("abc")
    assert regex.fullmatch("a-c")
    assert not regex.fullmatch("ac")
    assert not regex.fullmatch("abbc")


def test_translate_character_class():
    regex = re.compile(subject_fnmatch.translate("[abc]"))
    assert regex.fullmatch("a")
    assert regex.fullmatch("b")
    assert not regex.fullmatch("d")


def test_translate_negated_character_class():
    regex = re.compile(subject_fnmatch.translate("[!abc]"))
    assert regex.fullmatch("x")
    assert not regex.fullmatch("a")


def test_translate_unclosed_bracket_is_literal():
    regex = re.compile(subject_fnmatch.translate("[abc"))
    assert regex.fullmatch("[abc")
    assert not regex.fullmatch("abc")


def test_translate_empty_character_class_never_matches():
    regex = re.compile(subject_fnmatch.translate("[]"))
    assert not regex.fullmatch("")
    assert not regex.fullmatch("a")


def test_translate_negated_empty_character_class_matches_any_character():
    regex = re.compile(subject_fnmatch.translate("[!]"))
    assert regex.fullmatch("a")
    assert regex.fullmatch("]")
    assert not regex.fullmatch("")


def test_translate_closing_bracket_at_start_of_class():
    regex = re.compile(subject_fnmatch.translate("[]a]"))
    assert regex.fullmatch("]")
    assert regex.fullmatch("a")
    assert not regex.fullmatch("b")


def test_translate_hyphen_ranges():
    regex = re.compile(subject_fnmatch.translate("[a-z]"))
    assert regex.fullmatch("a")
    assert regex.fullmatch("m")
    assert regex.fullmatch("z")
    assert not regex.fullmatch("A")
    assert not regex.fullmatch("1")


def test_translate_special_regex_characters_are_escaped():
    for char in r".^$+{}()|\\":
        regex = re.compile(subject_fnmatch.translate(char))
        assert regex.fullmatch(char)


def test_translate_star_matches_newlines():
    regex = re.compile(subject_fnmatch.translate("*"))
    assert regex.fullmatch("first\nsecond")


def test_translate_question_mark_matches_newline():
    regex = re.compile(subject_fnmatch.translate("?"))
    assert regex.fullmatch("\n")


def test_translate_star_and_fixed_segments():
    regex = re.compile(subject_fnmatch.translate("*middle*end"))
    assert regex.fullmatch("prefixmiddlemoreend")
    assert regex.fullmatch("middleend")
    assert not regex.fullmatch("prefixmiddlemore")


def test_translate_multiple_star_segments():
    regex = re.compile(subject_fnmatch.translate("a*b*c"))
    assert regex.fullmatch("axybzzc")
    assert regex.fullmatch("abc")
    assert not regex.fullmatch("ac")


def test_translate_consecutive_stars_are_compressed():
    assert subject_fnmatch.translate("***") == subject_fnmatch.translate("*")


def test_translate_can_be_combined_with_regex_alternation():
    pattern = (
        subject_fnmatch.translate("*.txt")
        + "|"
        + subject_fnmatch.translate("*.py")
    )
    regex = re.compile(pattern)
    assert regex.fullmatch("file.txt")
    assert regex.fullmatch("module.py")
    assert not regex.fullmatch("file.md")


def test_compile_pattern_cache_reuses_patterns():
    subject_fnmatch._compile_pattern.cache_clear()
    subject_fnmatch.fnmatchcase("a.txt", "*.txt")
    first = subject_fnmatch._compile_pattern.cache_info()
    subject_fnmatch.fnmatchcase("b.txt", "*.txt")
    second = subject_fnmatch._compile_pattern.cache_info()

    assert first.misses == 1
    assert second.hits == 1
    assert second.misses == 1


def test_compile_pattern_cache_distinguishes_string_and_bytes():
    subject_fnmatch._compile_pattern.cache_clear()

    subject_fnmatch._compile_pattern("*.txt")
    subject_fnmatch._compile_pattern(b"*.txt")

    info = subject_fnmatch._compile_pattern.cache_info()
    assert info.misses == 2
    assert info.currsize == 2


def test_compile_pattern_cache_is_bounded():
    info = subject_fnmatch._compile_pattern.cache_info()
    assert info.maxsize == 32768


def test_fnmatchcase_accepts_bytes():
    assert subject_fnmatch.fnmatchcase(b"file.txt", b"*.txt")
    assert not subject_fnmatch.fnmatchcase(b"file.py", b"*.txt")


def test_fnmatchcase_accepts_non_ascii_bytes():
    assert subject_fnmatch.fnmatchcase(b"\xe9.txt", b"?.txt")
    assert not subject_fnmatch.fnmatchcase(b"\xe9.txt", b"??.txt")


def test_fnmatchcase_rejects_mixed_bytes_and_string_arguments():
    with pytest.raises(TypeError):
        subject_fnmatch.fnmatchcase("file.txt", b"*.txt")

    with pytest.raises(TypeError):
        subject_fnmatch.fnmatchcase(b"file.txt", "*.txt")


def test_filter_rejects_mixed_bytes_and_string_arguments():
    with pytest.raises(TypeError):
        subject_fnmatch.filter(["file.txt"], b"*.txt")

    with pytest.raises(TypeError):
        subject_fnmatch.filter([b"file.txt"], "*.txt")


def test_fnmatch_rejects_mixed_bytes_and_string_arguments():
    with pytest.raises(TypeError):
        subject_fnmatch.fnmatch("file.txt", b"*.txt")

    with pytest.raises(TypeError):
        subject_fnmatch.fnmatch(b"file.txt", "*.txt")


def test_translate_rejects_bytes():
    with pytest.raises(TypeError):
        subject_fnmatch.translate(b"*.txt")


def test_fnmatch_rejects_non_string_arguments():
    with pytest.raises(TypeError):
        subject_fnmatch.fnmatch(None, "*")

    with pytest.raises(TypeError):
        subject_fnmatch.fnmatch("file.txt", None)


def test_fnmatchcase_rejects_non_string_arguments():
    with pytest.raises(TypeError):
        subject_fnmatch.fnmatchcase(None, "*")

    with pytest.raises(TypeError):
        subject_fnmatch.fnmatchcase("file.txt", None)


def test_filter_rejects_invalid_pattern():
    with pytest.raises(TypeError):
        subject_fnmatch.filter(["file.txt"], None)


def test_filter_rejects_invalid_names():
    with pytest.raises(TypeError):
        subject_fnmatch.filter([None], "*")


def test_translate_accepts_empty_pattern():
    regex = re.compile(subject_fnmatch.translate(""))
    assert regex.fullmatch("")
    assert not regex.fullmatch("a")


def test_fnmatch_empty_name_and_pattern():
    assert subject_fnmatch.fnmatch("", "")
    assert not subject_fnmatch.fnmatch("a", "")
    assert not subject_fnmatch.fnmatch("", "?")