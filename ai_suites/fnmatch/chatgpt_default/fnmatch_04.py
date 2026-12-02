import os
import re

import pytest

import subject_fnmatch


class TestFnmatch:
    @pytest.mark.parametrize(
        ("name", "pattern", "expected"),
        [
            ("file.txt", "file.txt", True),
            ("file.txt", "*.txt", True),
            ("file.txt", "*.csv", False),
            ("anything", "*", True),
            ("", "*", True),
            ("", "", True),
            ("abc", "a?c", True),
            ("abc", "a??", True),
            ("abc", "a?", False),
            ("abc", "???", True),
            ("abc", "????", False),
            ("abc", "a[bc]c", True),
            ("abc", "a[b]c", False),
            ("abc", "a[!d]c", True),
            ("adc", "a[!b]c", True),
            ("abc", "a[!b]c", False),
            (".hidden", "*", True),
            (".hidden", ".*", True),
            ("foo.bar", "foo.bar", True),
            ("fooXbar", "foo.bar", False),
            ("abc", "a*c", True),
            ("ac", "a*c", True),
            ("abbc", "a**c", True),
            ("abc", "a***c", True),
            ("abc", "a*d", False),
            ("abc", "b*", False),
        ],
    )
    def test_fnmatchcase(self, name, pattern, expected):
        assert subject_fnmatch.fnmatchcase(name, pattern) is expected

    def test_fnmatch_uses_os_normcase(self):
        name = "Example.TXT"
        pattern = "*.txt"
        expected = subject_fnmatch.fnmatchcase(
            os.path.normcase(name),
            os.path.normcase(pattern),
        )
        assert subject_fnmatch.fnmatch(name, pattern) is expected

    def test_fnmatchcase_is_case_sensitive(self):
        assert subject_fnmatch.fnmatchcase("File.TXT", "*.txt") is False
        assert subject_fnmatch.fnmatchcase("File.TXT", "*.TXT") is True

    def test_fnmatchcase_does_not_normalize_case(self):
        assert subject_fnmatch.fnmatchcase("ABC", "abc") is False

    @pytest.mark.parametrize(
        ("name", "pattern", "expected"),
        [
            ("a", "[a-z]", True),
            ("m", "[a-z]", True),
            ("z", "[a-z]", True),
            ("A", "[a-z]", False),
            ("5", "[0-9]", True),
            ("x", "[0-9]", False),
            ("-", "[-]", True),
            ("]", "[]]", True),
            ("a", "[!]", True),
            ("", "[!]", False),
            ("a", "[]", False),
            ("[", "[", False),
            ("[abc", "[abc", False),
            ("[abc", "[[]abc", True),
            ("^", "[^]", True),
            ("[", "[[]", True),
        ],
    )
    def test_character_classes(self, name, pattern, expected):
        assert subject_fnmatch.fnmatchcase(name, pattern) is expected

    def test_character_class_with_range(self):
        assert subject_fnmatch.fnmatchcase("c", "[a-f]") is True
        assert subject_fnmatch.fnmatchcase("g", "[a-f]") is False

    def test_character_class_with_negated_range(self):
        assert subject_fnmatch.fnmatchcase("z", "[!a-f]") is True
        assert subject_fnmatch.fnmatchcase("c", "[!a-f]") is False

    def test_character_class_with_backslash(self):
        assert subject_fnmatch.fnmatchcase("\\", "[\\]") is True

    def test_character_class_with_set_operators(self):
        for pattern in ("[&]", "[~]", "[|]"):
            assert subject_fnmatch.fnmatchcase(pattern[1], pattern) is True

    def test_question_mark_matches_newline(self):
        assert subject_fnmatch.fnmatchcase("\n", "?") is True

    def test_star_matches_newline(self):
        assert subject_fnmatch.fnmatchcase("a\nb", "a*b") is True

    def test_star_matches_empty_string(self):
        assert subject_fnmatch.fnmatchcase("", "*") is True
        assert subject_fnmatch.fnmatchcase("abc", "a*c") is True

    def test_multiple_stars_are_compressed(self):
        assert subject_fnmatch.fnmatchcase("abcdef", "a***f") is True
        assert subject_fnmatch.fnmatchcase("abcdef", "a****z") is False

    def test_star_and_fixed_segments(self):
        assert subject_fnmatch.fnmatchcase("abcabc", "*abc") is True
        assert subject_fnmatch.fnmatchcase("abcabc", "abc*abc") is True
        assert subject_fnmatch.fnmatchcase("abcabc", "*abc*abc*") is True
        assert subject_fnmatch.fnmatchcase("abcabc", "a*b*c") is True
        assert subject_fnmatch.fnmatchcase("abcabc", "a*c*b") is False

    def test_literal_regex_metacharacters(self):
        for char in ".^$+{}()|\\\\":
            assert subject_fnmatch.fnmatchcase(char, char) is True
            assert subject_fnmatch.fnmatchcase("x", char) is False

    def test_fnmatchcase_returns_boolean(self):
        assert type(subject_fnmatch.fnmatchcase("abc", "a*")) is bool
        assert type(subject_fnmatch.fnmatchcase("abc", "z*")) is bool


class TestFilter:
    def test_filter_returns_matching_names(self):
        names = ["a.txt", "b.csv", "c.txt", "notes.md"]
        assert subject_fnmatch.filter(names, "*.txt") == [
            "a.txt",
            "c.txt",
        ]

    def test_filter_preserves_order(self):
        names = ["c.txt", "a.txt", "b.txt"]
        assert subject_fnmatch.filter(names, "*.txt") == names

    def test_filter_preserves_duplicates(self):
        names = ["a.txt", "a.txt", "b.txt"]
        assert subject_fnmatch.filter(names, "*.txt") == [
            "a.txt",
            "a.txt",
        ]

    def test_filter_empty_iterable(self):
        assert subject_fnmatch.filter([], "*") == []

    def test_filter_no_matches(self):
        assert subject_fnmatch.filter(["a.txt", "b.csv"], "*.md") == []

    def test_filter_accepts_generators(self):
        names = (name for name in ["a.txt", "b.csv", "c.txt"])
        assert subject_fnmatch.filter(names, "*.txt") == [
            "a.txt",
            "c.txt",
        ]

    def test_filter_does_not_modify_input_list(self):
        names = ["a.txt", "b.csv"]
        original = names.copy()
        subject_fnmatch.filter(names, "*.txt")
        assert names == original

    def test_filter_matches_hidden_names(self):
        names = [".hidden", "visible", ".config"]
        assert subject_fnmatch.filter(names, "*") == names

    def test_filter_matches_case_according_to_normcase(self):
        names = ["FILE.TXT", "file.txt"]
        expected = [
            name
            for name in names
            if subject_fnmatch.fnmatch(name, "*.txt")
        ]
        assert subject_fnmatch.filter(names, "*.txt") == expected


class TestTranslate:
    @pytest.mark.parametrize(
        ("pattern", "examples"),
        [
            ("*", ["", "abc", "a\nb"]),
            ("?", ["a", "\n"]),
            ("abc", ["abc"]),
            ("a*b", ["ab", "axb", "a123b"]),
            ("a?b", ["acb"]),
            ("[abc]", ["a", "b", "c"]),
            ("[!abc]", ["x", "z"]),
            ("[0-9]", ["0", "5", "9"]),
            ("[a-z]", ["a", "m", "z"]),
            ("[]]", ["]"]),
            ("[[]", ["["]),
            ("*.txt", ["a.txt", "notes.txt"]),
        ],
    )
    def test_translate_produces_matching_regex(self, pattern, examples):
        regex = re.compile(subject_fnmatch.translate(pattern))
        for example in examples:
            assert regex.match(example) is not None

    def test_translate_rejects_nonmatching_strings(self):
        regex = re.compile(subject_fnmatch.translate("*.txt"))
        assert regex.match("file.csv") is None
        assert regex.match("file.txt.bak") is None

    def test_translate_returns_string(self):
        assert isinstance(subject_fnmatch.translate("*.txt"), str)

    def test_translate_anchors_entire_string(self):
        regex = re.compile(subject_fnmatch.translate("abc"))
        assert regex.match("abc") is not None
        assert regex.match("xabc") is None
        assert regex.match("abcx") is None

    def test_translate_uses_dotall_group(self):
        translated = subject_fnmatch.translate("*")
        assert translated.startswith("(?s:")
        assert translated.endswith(r")\Z")

    def test_translate_escapes_literal_characters(self):
        for char in ".^$+{}()|\\\\":
            regex = re.compile(subject_fnmatch.translate(char))
            assert regex.match(char) is not None
            assert regex.match("x") is None

    def test_translate_empty_pattern(self):
        regex = re.compile(subject_fnmatch.translate(""))
        assert regex.match("") is not None
        assert regex.match("a") is None

    def test_translate_consecutive_stars(self):
        assert subject_fnmatch.translate("***") == subject_fnmatch.translate("*")

    def test_translate_unclosed_character_class(self):
        regex = re.compile(subject_fnmatch.translate("[abc"))
        assert regex.match("[abc") is not None
        assert regex.match("abc") is None

    def test_translate_empty_character_class(self):
        regex = re.compile(subject_fnmatch.translate("[]"))
        assert regex.match("") is None
        assert regex.match("a") is None

    def test_translate_negated_empty_character_class(self):
        regex = re.compile(subject_fnmatch.translate("[!]"))
        assert regex.match("a") is not None
        assert regex.match("") is None

    def test_translate_handles_adjacent_star_segments(self):
        regex = re.compile(subject_fnmatch.translate("*a*b*"))
        assert regex.match("ab") is not None
        assert regex.match("xxayybzz") is not None
        assert regex.match("bbb") is None

    def test_translate_results_can_be_joined_with_alternation(self):
        patterns = [
            subject_fnmatch.translate("*.txt"),
            subject_fnmatch.translate("*.csv"),
        ]
        regex = re.compile("|".join(patterns))
        assert regex.match("file.txt") is not None
        assert regex.match("file.csv") is not None
        assert regex.match("file.md") is None


class TestBytesPatterns:
    def test_fnmatchcase_with_bytes(self):
        assert subject_fnmatch.fnmatchcase(b"file.txt", b"*.txt") is True
        assert subject_fnmatch.fnmatchcase(b"file.csv", b"*.txt") is False

    def test_fnmatchcase_bytes_are_case_sensitive(self):
        assert subject_fnmatch.fnmatchcase(b"FILE.TXT", b"*.txt") is False
        assert subject_fnmatch.fnmatchcase(b"FILE.TXT", b"*.TXT") is True

    def test_filter_with_bytes(self):
        names = [b"a.txt", b"b.csv", b"c.txt"]
        assert subject_fnmatch.filter(names, b"*.txt") == [
            b"a.txt",
            b"c.txt",
        ]

    def test_bytes_and_string_patterns_use_distinct_cache_entries(self):
        subject_fnmatch._compile_pattern.cache_clear()
        subject_fnmatch.fnmatchcase("abc", "*")
        subject_fnmatch.fnmatchcase(b"abc", b"*")
        info = subject_fnmatch._compile_pattern.cache_info()
        assert info.misses == 2
        assert info.currsize == 2


class TestPatternCache:
    def setup_method(self):
        subject_fnmatch._compile_pattern.cache_clear()

    def teardown_method(self):
        subject_fnmatch._compile_pattern.cache_clear()

    def test_repeated_pattern_uses_cache(self):
        subject_fnmatch.fnmatchcase("abc", "a*")
        subject_fnmatch.fnmatchcase("axc", "a*")
        info = subject_fnmatch._compile_pattern.cache_info()
        assert info.misses == 1
        assert info.hits == 1

    def test_cache_clear_resets_statistics(self):
        subject_fnmatch.fnmatchcase("abc", "*")
        subject_fnmatch._compile_pattern.cache_clear()
        info = subject_fnmatch._compile_pattern.cache_info()
        assert info.hits == 0
        assert info.misses == 0
        assert info.currsize == 0

    def test_cache_is_bounded(self):
        assert subject_fnmatch._compile_pattern.cache_info().maxsize == 32768


class TestErrors:
    def test_fnmatchcase_rejects_mixed_string_and_bytes(self):
        with pytest.raises(TypeError):
            subject_fnmatch.fnmatchcase("abc", b"*")

        with pytest.raises(TypeError):
            subject_fnmatch.fnmatchcase(b"abc", "*")

    def test_fnmatch_rejects_mixed_string_and_bytes(self):
        with pytest.raises(TypeError):
            subject_fnmatch.fnmatch("abc", b"*")

        with pytest.raises(TypeError):
            subject_fnmatch.fnmatch(b"abc", "*")

    def test_filter_rejects_mixed_string_and_bytes(self):
        with pytest.raises(TypeError):
            subject_fnmatch.filter(["abc"], b"*")

        with pytest.raises(TypeError):
            subject_fnmatch.filter([b"abc"], "*")

    def test_translate_rejects_bytes(self):
        with pytest.raises(TypeError):
            subject_fnmatch.translate(b"*")

    def test_fnmatchcase_rejects_invalid_regex_class(self):
        with pytest.raises(re.error):
            subject_fnmatch.fnmatchcase("a", "[z-a]")

    def test_filter_rejects_invalid_regex_class(self):
        with pytest.raises(re.error):
            subject_fnmatch.filter(["a"], "[z-a]")

    def test_fnmatch_rejects_non_string_arguments(self):
        with pytest.raises(TypeError):
            subject_fnmatch.fnmatch(123, "*")

    def test_fnmatchcase_rejects_non_string_arguments(self):
        with pytest.raises(TypeError):
            subject_fnmatch.fnmatchcase(123, "*")

    def test_filter_rejects_non_iterable_names(self):
        with pytest.raises(TypeError):
            subject_fnmatch.filter(None, "*")