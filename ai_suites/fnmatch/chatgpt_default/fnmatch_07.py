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
            ("file.txt", "*.py", False),
            ("anything", "*", True),
            ("", "*", True),
            ("", "", True),
            ("a", "?", True),
            ("ab", "?", False),
            ("a", "??", False),
            ("abc", "a?c", True),
            ("abc", "a*d", False),
            ("abc", "a*c", True),
            ("abc", "a**c", True),
            ("abc", "***", True),
            ("hidden", ".*", False),
            (".hidden", ".*", True),
            ("file1", "file[123]", True),
            ("file2", "file[123]", True),
            ("file4", "file[123]", False),
            ("filea", "file[!123]", True),
            ("file1", "file[!123]", False),
            ("a", "[a-z]", True),
            ("m", "[a-z]", True),
            ("Z", "[a-z]", False),
            ("5", "[0-9]", True),
            ("-", "[-]", True),
            ("[", "[", False),
            ("[", r"\[", False),
        ],
    )
    def test_fnmatchcase(self, name, pattern, expected):
        assert subject_fnmatch.fnmatchcase(name, pattern) is expected

    @pytest.mark.parametrize(
        ("name", "pattern", "expected"),
        [
            ("report.txt", "*.txt", True),
            ("report.txt", "*.csv", False),
            ("", "*", True),
            ("a", "?", True),
            ("abc", "a*c", True),
            (".hidden", ".*", True),
            ("file1", "file[0-9]", True),
            ("filex", "file[!0-9]", True),
        ],
    )
    def test_fnmatch(self, name, pattern, expected):
        assert subject_fnmatch.fnmatch(name, pattern) is expected

    def test_fnmatch_case_normalization(self):
        name = "FILE.TXT"
        pattern = "*.txt"
        expected = os.path.normcase(name) == os.path.normcase(pattern.replace("*", ""))
        assert subject_fnmatch.fnmatch(name, pattern) is expected

    def test_fnmatchcase_is_case_sensitive(self):
        assert subject_fnmatch.fnmatchcase("FILE.TXT", "*.txt") is False
        assert subject_fnmatch.fnmatchcase("file.txt", "*.TXT") is False
        assert subject_fnmatch.fnmatchcase("FILE.TXT", "*.TXT") is True

    def test_fnmatch_does_not_special_case_initial_period(self):
        assert subject_fnmatch.fnmatch(".config", "*") is True
        assert subject_fnmatch.fnmatch(".config", ".*") is True
        assert subject_fnmatch.fnmatch("config", ".*") is False

    def test_fnmatchcase_matches_entire_filename(self):
        assert subject_fnmatch.fnmatchcase("prefix-file.txt", "file.txt") is False
        assert subject_fnmatch.fnmatchcase("file.txt-extra", "file.txt") is False

    def test_fnmatchcase_matches_newlines(self):
        assert subject_fnmatch.fnmatchcase("a\nb", "a?b") is True
        assert subject_fnmatch.fnmatchcase("a\nb", "a*b") is True
        assert subject_fnmatch.fnmatchcase("a\nb", "*") is True


class TestFilter:
    def test_filter_returns_matching_names(self):
        names = ["a.py", "b.txt", "c.py", "d.csv"]
        assert subject_fnmatch.filter(names, "*.py") == ["a.py", "c.py"]

    def test_filter_preserves_original_names(self):
        names = ["A.py", "a.py", "B.py"]
        expected = [
            name for name in names
            if subject_fnmatch.fnmatchcase(name, "*.py")
        ]
        assert subject_fnmatch.filter(names, "*.py") == expected

    def test_filter_preserves_order(self):
        names = ["third.py", "first.py", "second.py"]
        assert subject_fnmatch.filter(names, "*.py") == names

    def test_filter_empty_iterable(self):
        assert subject_fnmatch.filter([], "*.py") == []

    def test_filter_no_matches(self):
        assert subject_fnmatch.filter(["a.txt", "b.csv"], "*.py") == []

    def test_filter_accepts_generator(self):
        names = (name for name in ["a.py", "b.txt", "c.py"])
        assert subject_fnmatch.filter(names, "*.py") == ["a.py", "c.py"]

    def test_filter_accepts_tuple(self):
        names = ("a.py", "b.txt", "c.py")
        assert subject_fnmatch.filter(names, "*.py") == ["a.py", "c.py"]

    def test_filter_does_not_modify_input_list(self):
        names = ["a.py", "b.txt", "c.py"]
        original = names.copy()
        subject_fnmatch.filter(names, "*.py")
        assert names == original

    def test_filter_matches_everything(self):
        names = ["", "a", ".hidden", "file.txt"]
        assert subject_fnmatch.filter(names, "*") == names

    def test_filter_with_character_classes(self):
        names = ["file1", "file2", "filea", "file9"]
        assert subject_fnmatch.filter(names, "file[12]") == [
            "file1", "file2"
        ]


class TestTranslate:
    @pytest.mark.parametrize(
        ("pattern", "expected"),
        [
            ("", r"(?s:)\Z"),
            ("abc", r"(?s:abc)\Z"),
            ("*", r"(?s:.*)\Z"),
            ("?", r"(?s:.)\Z"),
            ("a?", r"(?s:a.)\Z"),
            ("a*", r"(?s:a.*)\Z"),
            ("*a", r"(?s:.*a)\Z"),
            ("**", r"(?s:.*)\Z"),
            ("***", r"(?s:.*)\Z"),
            ("a**b", r"(?s:a(?>.*?b))\Z"),
            ("*a*b", r"(?s:(?>.*?a).*b)\Z"),
            ("a*b*c", r"(?s:a(?>.*?b).*c)\Z"),
            (".", r"(?s:\.)\Z"),
            ("[", r"(?s:\[)\Z"),
            ("abc[", r"(?s:abc\[)\Z"),
            ("[abc", r"(?s:\[abc)\Z"),
            ("[a-z]", r"(?s:[a-z])\Z"),
            ("[!a]", r"(?s:[^a])\Z"),
            ("[abc]", r"(?s:[abc])\Z"),
            ("[]a]", r"(?s:[]a])\Z"),
            ("[!]", r"(?s:.)\Z"),
            ("[]", r"(?s:\[\])\Z"),
        ],
    )
    def test_translate_exact_regex(self, pattern, expected):
        assert subject_fnmatch.translate(pattern) == expected

    def test_translate_returns_string(self):
        assert isinstance(subject_fnmatch.translate("*.txt"), str)

    def test_translate_result_is_valid_regex(self):
        patterns = [
            "*",
            "?",
            "*.txt",
            "[a-z]",
            "[!0-9]",
            "file[123].txt",
            "a*b*c",
            "[abc",
            "[]",
        ]
        for pattern in patterns:
            translated = subject_fnmatch.translate(pattern)
            assert isinstance(re.compile(translated), re.Pattern)

    @pytest.mark.parametrize(
        ("pattern", "names"),
        [
            ("*", ["", "a", "abc", "a\nb"]),
            ("?", ["a", "\n"]),
            ("*.txt", ["a.txt", "report.txt"]),
            ("file[0-9]", ["file0", "file5", "file9"]),
            ("file[!0-9]", ["filea", "filex"]),
            ("[a-z]", ["a", "m", "z"]),
        ],
    )
    def test_translated_regex_matches_expected_names(self, pattern, names):
        regex = re.compile(subject_fnmatch.translate(pattern))
        for name in names:
            assert regex.match(name) is not None

    @pytest.mark.parametrize(
        ("pattern", "names"),
        [
            ("?", ["", "ab"]),
            ("*.txt", ["a.py", "txt"]),
            ("file[0-9]", ["filea", "file10"]),
            ("file[!0-9]", ["file5"]),
            ("[a-z]", ["A", "1", "ab"]),
        ],
    )
    def test_translated_regex_rejects_unexpected_names(self, pattern, names):
        regex = re.compile(subject_fnmatch.translate(pattern))
        for name in names:
            assert regex.match(name) is None

    def test_translate_escapes_regex_metacharacters(self):
        for char in ".^$+{}()|":
            pattern = char
            assert subject_fnmatch.fnmatchcase(char, pattern)
            assert not subject_fnmatch.fnmatchcase("x", pattern)

    def test_translate_supports_regex_alternation_composition(self):
        combined = re.compile(
            subject_fnmatch.translate("*.py")
            + "|"
            + subject_fnmatch.translate("*.txt")
        )
        assert combined.match("script.py") is not None
        assert combined.match("notes.txt") is not None
        assert combined.match("image.png") is None

    def test_translate_escapes_character_class_set_operations(self):
        for pattern in ("[a&b]", "[a~b]", "[a|b]"):
            translated = subject_fnmatch.translate(pattern)
            assert isinstance(re.compile(translated), re.Pattern)

    def test_translate_empty_character_class_never_matches(self):
        regex = re.compile(subject_fnmatch.translate("[]"))
        assert regex.match("") is None
        assert regex.match("a") is None

    def test_translate_consecutive_stars_are_compressed(self):
        assert subject_fnmatch.translate("***") == subject_fnmatch.translate("*")
        assert subject_fnmatch.translate("a***b") == subject_fnmatch.translate("a*b")


class TestBytesPatterns:
    def test_bytes_pattern_matches_bytes_filename(self):
        assert subject_fnmatch.fnmatchcase(b"file.txt", b"*.txt") is True
        assert subject_fnmatch.fnmatchcase(b"file.py", b"*.txt") is False

    def test_bytes_pattern_supports_question_mark(self):
        assert subject_fnmatch.fnmatchcase(b"abc", b"a?c") is True
        assert subject_fnmatch.fnmatchcase(b"ab", b"a?c") is False

    def test_bytes_pattern_supports_character_classes(self):
        assert subject_fnmatch.fnmatchcase(b"file5", b"file[0-9]") is True
        assert subject_fnmatch.fnmatchcase(b"filex", b"file[0-9]") is False

    def test_bytes_pattern_supports_non_ascii_bytes(self):
        assert subject_fnmatch.fnmatchcase(b"\xe9.txt", b"*.txt") is True

    def test_bytes_and_string_patterns_are_cached_separately(self):
        subject_fnmatch._compile_pattern.cache_clear()
        subject_fnmatch.fnmatchcase("a", "a")
        subject_fnmatch.fnmatchcase(b"a", b"a")
        info = subject_fnmatch._compile_pattern.cache_info()
        assert info.misses == 2
        assert info.currsize == 2

    def test_bytes_pattern_with_string_filename_raises_type_error(self):
        with pytest.raises(TypeError):
            subject_fnmatch.fnmatchcase("file.txt", b"*.txt")

    def test_string_pattern_with_bytes_filename_raises_type_error(self):
        with pytest.raises(TypeError):
            subject_fnmatch.fnmatchcase(b"file.txt", "*.txt")

    def test_filter_bytes_names_and_pattern(self):
        names = [b"a.py", b"b.txt", b"c.py"]
        assert subject_fnmatch.filter(names, b"*.py") == [b"a.py", b"c.py"]


class TestErrors:
    def test_fnmatch_non_string_name_raises_type_error(self):
        with pytest.raises(TypeError):
            subject_fnmatch.fnmatch(123, "*")

    def test_fnmatch_non_string_pattern_raises_type_error(self):
        with pytest.raises(TypeError):
            subject_fnmatch.fnmatch("file.txt", 123)

    def test_fnmatchcase_non_string_pattern_raises_type_error(self):
        with pytest.raises(TypeError):
            subject_fnmatch.fnmatchcase("file.txt", 123)

    def test_translate_non_string_pattern_raises_type_error(self):
        with pytest.raises(TypeError):
            subject_fnmatch.translate(None)

    def test_filter_non_iterable_names_raises_type_error(self):
        with pytest.raises(TypeError):
            subject_fnmatch.filter(None, "*.py")

    def test_filter_non_string_pattern_raises_type_error(self):
        with pytest.raises(TypeError):
            subject_fnmatch.filter(["a.py"], 123)


class TestPatternCache:
    def setup_method(self):
        self.original_cache = subject_fnmatch._compile_pattern.cache_info()
        subject_fnmatch._compile_pattern.cache_clear()

    def teardown_method(self):
        subject_fnmatch._compile_pattern.cache_clear()

    def test_cache_records_misses_and_hits(self):
        subject_fnmatch.fnmatchcase("a.txt", "*.txt")
        subject_fnmatch.fnmatchcase("b.txt", "*.txt")

        info = subject_fnmatch._compile_pattern.cache_info()
        assert info.misses == 1
        assert info.hits == 1
        assert info.currsize == 1

    def test_cache_is_bounded(self):
        assert subject_fnmatch._compile_pattern.cache_info().maxsize == 32768

    def test_cache_distinguishes_typed_arguments(self):
        subject_fnmatch.fnmatchcase("a", "a")
        subject_fnmatch.fnmatchcase(b"a", b"a")

        info = subject_fnmatch._compile_pattern.cache_info()
        assert info.misses == 2
        assert info.currsize == 2

    def test_cache_clear_resets_statistics(self):
        subject_fnmatch.fnmatchcase("a", "a")
        subject_fnmatch._compile_pattern.cache_clear()

        info = subject_fnmatch._compile_pattern.cache_info()
        assert info.hits == 0
        assert info.misses == 0
        assert info.currsize == 0