import pytest
import subject_string


def test_public_constants():
    assert subject_string.whitespace == " \t\n\r\v\f"
    assert subject_string.ascii_lowercase == "abcdefghijklmnopqrstuvwxyz"
    assert subject_string.ascii_uppercase == "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    assert subject_string.ascii_letters == (
        "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ"
    )
    assert subject_string.digits == "0123456789"
    assert subject_string.hexdigits == "0123456789abcdefABCDEF"
    assert subject_string.octdigits == "01234567"
    assert subject_string.punctuation == r"""!"#$%&'()*+,-./:;<=>?@[\]^_`{|}~"""
    assert subject_string.printable == (
        subject_string.digits
        + subject_string.ascii_letters
        + subject_string.punctuation
        + subject_string.whitespace
    )


def test_public_constants_character_counts():
    assert len(subject_string.whitespace) == 6
    assert len(subject_string.ascii_lowercase) == 26
    assert len(subject_string.ascii_uppercase) == 26
    assert len(subject_string.ascii_letters) == 52
    assert len(subject_string.digits) == 10
    assert len(subject_string.hexdigits) == 22
    assert len(subject_string.octdigits) == 8
    assert len(subject_string.punctuation) == 32
    assert len(subject_string.printable) == 100


def test_public_constants_are_ascii_and_unique():
    for value in (
        subject_string.whitespace,
        subject_string.ascii_lowercase,
        subject_string.ascii_uppercase,
        subject_string.ascii_letters,
        subject_string.digits,
        subject_string.hexdigits,
        subject_string.octdigits,
        subject_string.punctuation,
        subject_string.printable,
    ):
        assert value.isascii()

    assert len(set(subject_string.ascii_lowercase)) == 26
    assert len(set(subject_string.ascii_uppercase)) == 26
    assert len(set(subject_string.digits)) == 10


def test_all_contains_documented_public_names():
    expected = {
        "ascii_letters",
        "ascii_lowercase",
        "ascii_uppercase",
        "capwords",
        "digits",
        "hexdigits",
        "octdigits",
        "printable",
        "punctuation",
        "whitespace",
        "Formatter",
        "Template",
    }
    assert set(subject_string.__all__) == expected


@pytest.mark.parametrize(
    ("value", "expected"),
    [
        ("hello world", "Hello World"),
        (" aBc  dEf ", "Abc Def"),
        ("", ""),
        ("hello", "Hello"),
        ("HELLO WORLD", "Hello World"),
        ("one\ttwo\nthree", "One Two Three"),
        ("  multiple   spaces  ", "Multiple Spaces"),
        ("123 abc", "123 Abc"),
        ("éCOLE CAFÉ", "École Café"),
    ],
)
def test_capwords_default_separator(value, expected):
    assert subject_string.capwords(value) == expected


@pytest.mark.parametrize(
    ("value", "separator", "expected"),
    [
        ("one,two,three", ",", "One,Two,Three"),
        ("a::b::c", "::", "A::B::C"),
        ("one two three", " ", "One Two Three"),
        ("a,,b,", ",", "A,,B,"),
        ("", ",", ""),
        ("hello", ",", "Hello"),
        ("  one  two  ", " ", "  One  Two  "),
        ("a-b-c", "-", "A-B-C"),
    ],
)
def test_capwords_custom_separator(value, separator, expected):
    assert subject_string.capwords(value, separator) == expected


def test_capwords_with_none_separator():
    assert subject_string.capwords("  one\t two\nthree  ", None) == (
        "One Two Three"
    )


def test_capwords_with_empty_separator():
    assert subject_string.capwords("one two") == "One Two"


def test_capwords_requires_string():
    with pytest.raises(AttributeError):
        subject_string.capwords(None)


def test_template_basic_substitution():
    template = subject_string.Template("Hello, $name!")
    assert template.substitute(name="World") == "Hello, World!"


def test_template_braced_substitution():
    template = subject_string.Template("Hello, ${name}!")
    assert template.substitute({"name": "World"}) == "Hello, World!"


def test_template_multiple_substitutions():
    template = subject_string.Template("$first and ${second}")
    assert template.substitute(first="one", second="two") == "one and two"


def test_template_escaped_delimiter():
    template = subject_string.Template("Price: $$5")
    assert template.substitute() == "Price: $5"
    assert template.safe_substitute() == "Price: $5"


def test_template_repeated_identifiers():
    template = subject_string.Template("$name, $name, ${name}")
    assert template.substitute(name="Alice") == "Alice, Alice, Alice"


def test_template_identifier_order_and_uniqueness():
    template = subject_string.Template("$a $b ${a} $c $b")
    assert template.get_identifiers() == ["a", "b", "c"]


def test_template_empty_string():
    template = subject_string.Template("")
    assert template.substitute() == ""
    assert template.safe_substitute() == ""
    assert template.is_valid()
    assert template.get_identifiers() == []


def test_template_without_placeholders():
    template = subject_string.Template("plain text")
    assert template.substitute() == "plain text"
    assert template.safe_substitute() == "plain text"
    assert template.is_valid()
    assert template.get_identifiers() == []


def test_template_substitute_with_mapping():
    template = subject_string.Template("$name is $age")
    assert template.substitute({"name": "Alice", "age": 20}) == (
        "Alice is 20"
    )


def test_template_keyword_arguments_override_mapping():
    template = subject_string.Template("$name")
    assert template.substitute({"name": "Alice"}, name="Bob") == "Bob"


def test_template_mapping_and_keyword_arguments():
    template = subject_string.Template("$first $second")
    assert template.substitute(
        {"first": "one", "second": "two"},
        second="override",
    ) == "one override"


def test_template_values_are_converted_to_strings():
    template = subject_string.Template("$number $boolean $none")
    assert template.substitute(
        number=42,
        boolean=True,
        none=None,
    ) == "42 True None"


def test_template_missing_key_raises_key_error():
    template = subject_string.Template("$missing")
    with pytest.raises(KeyError, match="missing"):
        template.substitute({})


def test_template_missing_key_with_keywords_raises_key_error():
    template = subject_string.Template("$missing")
    with pytest.raises(KeyError):
        template.substitute()


def test_template_safe_substitute_preserves_missing_placeholders():
    template = subject_string.Template("$name and ${missing}")
    assert template.safe_substitute(name="Alice") == (
        "Alice and ${missing}"
    )


def test_template_safe_substitute_preserves_invalid_placeholders():
    template = subject_string.Template("Hello $name and $!")
    assert template.safe_substitute(name="Alice") == "Hello Alice and $!"


@pytest.mark.parametrize(
    "value",
    [
        "$",
        "Hello $!",
        "${}",
        "${123}",
        "$123",
        "$-name",
        "before ${name",
        "before ${name!}",
    ],
)
def test_template_invalid_placeholders(value):
    template = subject_string.Template(value)
    assert not template.is_valid()


@pytest.mark.parametrize(
    "value",
    [
        "$",
        "$!",
        "${}",
        "${123}",
        "$123",
        "$-name",
    ],
)
def test_template_substitute_invalid_placeholder_raises(value):
    template = subject_string.Template(value)
    with pytest.raises(ValueError, match="Invalid placeholder"):
        template.substitute(name="Alice")


def test_template_invalid_placeholder_reports_line_and_column():
    template = subject_string.Template("first line\nsecond $!")
    with pytest.raises(
        ValueError,
        match=r"line 2, col 8",
    ):
        template.substitute()


def test_template_invalid_placeholder_on_first_line():
    template = subject_string.Template("abc $!")
    with pytest.raises(
        ValueError,
        match=r"line 1, col 5",
    ):
        template.substitute()


def test_template_multiline_invalid_placeholder_position():
    template = subject_string.Template("one\ntwo\n$")
    with pytest.raises(
        ValueError,
        match=r"line 3, col 1",
    ):
        template.substitute()


def test_template_identifier_pattern():
    template = subject_string.Template(
        "$name $_private $name123 ${_other2}"
    )
    assert template.get_identifiers() == [
        "name",
        "_private",
        "name123",
        "_other2",
    ]


def test_template_identifier_must_start_with_letter_or_underscore():
    for value in ("$1abc", "$-abc", "${123abc}"):
        assert not subject_string.Template(value).is_valid()


def test_template_identifier_allows_ascii_letters_and_digits():
    template = subject_string.Template("$abc123 $_a1")
    assert template.is_valid()
    assert template.get_identifiers() == ["abc123", "_a1"]


def test_template_identifier_matching_is_case_insensitive():
    template = subject_string.Template("$Name ${NAME}")
    assert template.is_valid()
    assert template.get_identifiers() == ["Name", "NAME"]
    assert template.substitute(Name="Alice", NAME="Bob") == "Alice Bob"


def test_template_unicode_identifier_is_invalid():
    template = subject_string.Template("$éclair")
    assert not template.is_valid()


def test_template_safe_substitute_unicode_identifier():
    template = subject_string.Template("$éclair")
    assert template.safe_substitute() == "$éclair"


def test_template_delimiter_class_attribute():
    assert subject_string.Template.delimiter == "$"


def test_template_pattern_is_compiled():
    assert hasattr(subject_string.Template.pattern, "sub")
    assert hasattr(subject_string.Template.pattern, "finditer")


def test_template_instance_stores_original_template():
    template = subject_string.Template("Hello $name")
    assert template.template == "Hello $name"


def test_formatter_basic_positional_formatting():
    formatter = subject_string.Formatter()
    assert formatter.format("Hello, {}!", "World") == "Hello, World!"


def test_formatter_manual_positional_formatting():
    formatter = subject_string.Formatter()
    assert formatter.format("{1}, {0}", "first", "second") == (
        "second, first"
    )


def test_formatter_keyword_formatting():
    formatter = subject_string.Formatter()
    assert formatter.format(
        "{name} is {age}",
        name="Alice",
        age=20,
    ) == "Alice is 20"


def test_formatter_mixed_positional_and_keyword_formatting():
    formatter = subject_string.Formatter()
    assert formatter.format(
        "{} {name}",
        "hello",
        name="world",
    ) == "hello world"


def test_formatter_literal_text():
    formatter = subject_string.Formatter()
    assert formatter.format("plain text") == "plain text"


def test_formatter_escaped_braces():
    formatter = subject_string.Formatter()
    assert formatter.format("{{hello}}") == "{hello}"


def test_formatter_format_specification():
    formatter = subject_string.Formatter()
    assert formatter.format("{:.2f}", 3.14159) == "3.14"
    assert formatter.format("{:04d}", 7) == "0007"


def test_formatter_conversion_string():
    formatter = subject_string.Formatter()
    assert formatter.format("{!s}", 123) == "123"


def test_formatter_conversion_repr():
    formatter = subject_string.Formatter()
    assert formatter.format("{!r}", "hello") == "'hello'"


def test_formatter_conversion_ascii():
    formatter = subject_string.Formatter()
    assert formatter.format("{!a}", "café") == "'caf\\xe9'"


def test_formatter_unknown_conversion_raises_value_error():
    formatter = subject_string.Formatter()
    with pytest.raises(ValueError, match="Unknown conversion specifier"):
        formatter.format("{!x}", "hello")


def test_formatter_missing_positional_argument_raises_index_error():
    formatter = subject_string.Formatter()
    with pytest.raises(IndexError):
        formatter.format("{}")


def test_formatter_missing_keyword_argument_raises_key_error():
    formatter = subject_string.Formatter()
    with pytest.raises(KeyError):
        formatter.format("{missing}")


def test_formatter_manual_indexing():
    formatter = subject_string.Formatter()
    assert formatter.format("{0} {1}", "a", "b") == "a b"


def test_formatter_automatic_indexing():
    formatter = subject_string.Formatter()
    assert formatter.format("{} {}", "a", "b") == "a b"


def test_formatter_cannot_mix_automatic_and_manual_indexing():
    formatter = subject_string.Formatter()
    with pytest.raises(ValueError, match="cannot switch"):
        formatter.format("{} {0}", "a")


def test_formatter_cannot_switch_from_manual_to_automatic_indexing():
    formatter = subject_string.Formatter()
    with pytest.raises(ValueError, match="cannot switch"):
        formatter.format("{0} {}", "a")


def test_formatter_nested_format_specification():
    formatter = subject_string.Formatter()
    assert formatter.format("{0:{1}}", "hello", "10") == "hello     "


def test_formatter_nested_dynamic_width():
    formatter = subject_string.Formatter()
    assert formatter.format("{value:>{width}}", value="x", width=5) == (
        "    x"
    )


def test_formatter_attribute_access():
    formatter = subject_string.Formatter()

    class Person:
        name = "Alice"

    assert formatter.format("{0.name}", Person()) == "Alice"


def test_formatter_item_access():
    formatter = subject_string.Formatter()
    assert formatter.format("{0[1]}", ["zero", "one"]) == "one"


def test_formatter_nested_attribute_and_item_access():
    formatter = subject_string.Formatter()

    class Item:
        def __init__(self):
            self.values = ["a", "b"]

    assert formatter.format("{0.values[1]}", Item()) == "b"


def test_formatter_get_value_with_integer_key():
    formatter = subject_string.Formatter()
    assert formatter.get_value(0, ("hello",), {}) == "hello"


def test_formatter_get_value_with_string_key():
    formatter = subject_string.Formatter()
    assert formatter.get_value("name", (), {"name": "Alice"}) == "Alice"


def test_formatter_get_value_missing_integer_key():
    formatter = subject_string.Formatter()
    with pytest.raises(IndexError):
        formatter.get_value(1, ("hello",), {})


def test_formatter_get_value_missing_string_key():
    formatter = subject_string.Formatter()
    with pytest.raises(KeyError):
        formatter.get_value("missing", (), {})


def test_formatter_convert_field_without_conversion():
    formatter = subject_string.Formatter()
    value = object()
    assert formatter.convert_field(value, None) is value


def test_formatter_convert_field_string_conversion():
    formatter = subject_string.Formatter()
    assert formatter.convert_field(123, "s") == "123"


def test_formatter_convert_field_repr_conversion():
    formatter = subject_string.Formatter()
    assert formatter.convert_field("hello", "r") == "'hello'"


def test_formatter_convert_field_ascii_conversion():
    formatter = subject_string.Formatter()
    assert formatter.convert_field("é", "a") == "'\\xe9'"


def test_formatter_convert_field_invalid_conversion():
    formatter = subject_string.Formatter()
    with pytest.raises(ValueError, match="Unknown conversion specifier"):
        formatter.convert_field("value", "x")


def test_formatter_format_field():
    formatter = subject_string.Formatter()
    assert formatter.format_field(42, "04d") == "0042"
    assert formatter.format_field("hello", "") == "hello"


def test_formatter_parse():
    formatter = subject_string.Formatter()
    parsed = list(formatter.parse("Hello {name}!"))
    assert parsed == [
        ("Hello ", "name", "", None),
        ("!", None, None, None),
    ]


def test_formatter_parse_empty_string():
    formatter = subject_string.Formatter()
    assert list(formatter.parse("")) == []


def test_formatter_parse_literal_string():
    formatter = subject_string.Formatter()
    assert list(formatter.parse("plain")) == [
        ("plain", None, None, None)
    ]


def test_formatter_malformed_braces_raise_value_error():
    formatter = subject_string.Formatter()
    with pytest.raises(ValueError):
        formatter.format("{", "value")

    with pytest.raises(ValueError):
        formatter.format("}", "value")


def test_formatter_formatting_invalid_numeric_specification():
    formatter = subject_string.Formatter()
    with pytest.raises(ValueError):
        formatter.format("{:d}", "not a number")


def test_formatter_formatting_out_of_range_index():
    formatter = subject_string.Formatter()
    with pytest.raises(IndexError):
        formatter.format("{2}", "a", "b")


def test_formatter_vformat():
    formatter = subject_string.Formatter()
    assert formatter.vformat(
        "{0} {name}",
        ("hello",),
        {"name": "world"},
    ) == "hello world"


def test_formatter_check_unused_args_is_noop():
    formatter = subject_string.Formatter()
    assert formatter.check_unused_args(
        {0},
        ("hello",),
        {},
    ) is None


def test_formatter_recursion_depth_limit():
    formatter = subject_string.Formatter()
    with pytest.raises(ValueError, match="Max string recursion exceeded"):
        formatter._vformat("", (), {}, set(), -1)


def test_formatter_unused_arguments_are_allowed():
    formatter = subject_string.Formatter()
    assert formatter.format("hello", "unused", unused="value") == "hello"


def test_formatter_format_accepts_zero_arguments():
    formatter = subject_string.Formatter()
    assert formatter.format("plain text") == "plain text"