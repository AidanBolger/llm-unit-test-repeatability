import pytest

import subject_string


def test_public_string_constants():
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


def test_string_constants_contain_expected_characters():
    assert len(subject_string.whitespace) == 6
    assert len(subject_string.ascii_lowercase) == 26
    assert len(subject_string.ascii_uppercase) == 26
    assert len(subject_string.ascii_letters) == 52
    assert len(subject_string.digits) == 10
    assert len(subject_string.hexdigits) == 22
    assert len(subject_string.octdigits) == 8
    assert len(subject_string.punctuation) == 32
    assert len(subject_string.printable) == 100

    for character in subject_string.ascii_lowercase:
        assert character in subject_string.ascii_letters

    for character in subject_string.ascii_uppercase:
        assert character in subject_string.ascii_letters

    for character in subject_string.octdigits:
        assert character in subject_string.digits

    for character in subject_string.hexdigits:
        assert character in subject_string.digits + "abcdefABCDEF"


def test_all_printable_characters_are_unique():
    assert len(set(subject_string.printable)) == len(subject_string.printable)


def test_all_exports_are_available():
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
    ("source", "expected"),
    [
        ("hello world", "Hello World"),
        (" aBc  dEf ", "Abc Def"),
        ("", ""),
        ("hello", "Hello"),
        ("HELLO WORLD", "Hello World"),
        ("multiple\tspaces\nand lines", "Multiple Spaces And Lines"),
        ("one  two   three", "One Two Three"),
        ("123 abc", "123 Abc"),
        ("éCOLE", "École"),
    ],
)
def test_capwords_default_separator(source, expected):
    assert subject_string.capwords(source) == expected


def test_capwords_none_separator():
    assert subject_string.capwords("  hello\tworld\nagain  ", None) == (
        "Hello World Again"
    )


@pytest.mark.parametrize(
    ("source", "separator", "expected"),
    [
        ("one,two,three", ",", "One,Two,Three"),
        ("a::b::c", "::", "A::B::C"),
        (" hello world ", " ", " Hello World "),
        ("one--two--three", "--", "One--Two--Three"),
        ("", ",", ""),
        ("single", ",", "Single"),
        ("a,,b", ",", "A,,B"),
    ],
)
def test_capwords_custom_separator(source, separator, expected):
    assert subject_string.capwords(source, separator) == expected


def test_capwords_preserves_empty_fields_with_explicit_separator():
    assert subject_string.capwords(",hello,,world,", ",") == (
        ",Hello,,World,"
    )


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
    template = subject_string.Template("Price: $$100")
    assert template.substitute() == "Price: $100"


def test_template_repeated_identifiers():
    template = subject_string.Template("$name, $name, ${name}")
    assert template.substitute(name="Alice") == "Alice, Alice, Alice"


def test_template_identifier_case_insensitive_pattern():
    template = subject_string.Template("$NAME")
    assert template.substitute(NAME="value") == "value"


def test_template_mapping_substitution():
    template = subject_string.Template("$name is $age")
    assert template.substitute({"name": "Alice", "age": 20}) == (
        "Alice is 20"
    )


def test_template_keyword_arguments_override_mapping():
    template = subject_string.Template("$name")
    assert template.substitute({"name": "Alice"}, name="Bob") == "Bob"


def test_template_mapping_without_keyword_arguments():
    template = subject_string.Template("$value")
    assert template.substitute({"value": 42}) == "42"


def test_template_values_are_converted_to_strings():
    template = subject_string.Template("$number $boolean $none")
    assert template.substitute(
        number=123,
        boolean=True,
        none=None,
    ) == "123 True None"


def test_template_missing_key_raises_key_error():
    template = subject_string.Template("$missing")
    with pytest.raises(KeyError, match="missing"):
        template.substitute()


def test_template_missing_braced_key_raises_key_error():
    template = subject_string.Template("${missing}")
    with pytest.raises(KeyError, match="missing"):
        template.substitute({})


@pytest.mark.parametrize(
    "source",
    [
        "$",
        "$!",
        "$-",
        "${}",
        "${invalid-name}",
        "$9name",
        "$ name",
    ],
)
def test_template_invalid_placeholder_raises_value_error(source):
    template = subject_string.Template(source)
    with pytest.raises(ValueError, match="Invalid placeholder"):
        template.substitute()


@pytest.mark.parametrize(
    ("source", "expected"),
    [
        ("$name", "$name"),
        ("${name}", "${name}"),
        ("$", "$"),
        ("$!", "$!"),
        ("${invalid-name}", "${invalid-name}"),
        ("Hello $missing", "Hello $missing"),
    ],
)
def test_template_safe_substitute_preserves_invalid_or_missing(
    source, expected
):
    template = subject_string.Template(source)
    assert template.safe_substitute() == expected


def test_template_safe_substitute_replaces_available_values():
    template = subject_string.Template("$first and $second")
    assert template.safe_substitute(first="one") == "one and $second"


def test_template_safe_substitute_with_mapping_and_keywords():
    template = subject_string.Template("$first $second")
    assert template.safe_substitute(
        {"first": "one", "second": "two"},
        second="override",
    ) == "one override"


def test_template_is_valid_for_valid_placeholders():
    template = subject_string.Template("Hello $name and ${other} $$")
    assert template.is_valid() is True


def test_template_is_valid_for_plain_text():
    assert subject_string.Template("plain text").is_valid() is True


@pytest.mark.parametrize(
    "source",
    [
        "$",
        "$!",
        "${}",
        "${bad-name}",
        "$9name",
    ],
)
def test_template_is_invalid_for_malformed_placeholders(source):
    assert subject_string.Template(source).is_valid() is False


def test_template_get_identifiers_returns_unique_identifiers_in_order():
    template = subject_string.Template(
        "$first ${second} $first $third ${second}"
    )
    assert template.get_identifiers() == ["first", "second", "third"]


def test_template_get_identifiers_returns_empty_list_without_identifiers():
    assert subject_string.Template("plain text $$").get_identifiers() == []


def test_template_get_identifiers_includes_identifiers_from_valid_template():
    template = subject_string.Template("$name ${value} $$")
    assert template.get_identifiers() == ["name", "value"]


def test_template_get_identifiers_ignores_invalid_placeholders():
    template = subject_string.Template("$name $ ${bad-name} $other")
    assert template.get_identifiers() == ["name", "other"]


def test_template_invalid_placeholder_reports_line_and_column():
    template = subject_string.Template("first line\nsecond $!")
    with pytest.raises(
        ValueError,
        match=r"Invalid placeholder in string: line 2, col 8",
    ):
        template.substitute()


def test_template_invalid_placeholder_on_first_line_reports_position():
    template = subject_string.Template("abc $!")
    with pytest.raises(
        ValueError,
        match=r"Invalid placeholder in string: line 1, col 5",
    ):
        template.substitute()


def test_template_delimiter_attribute():
    assert subject_string.Template.delimiter == "$"


def test_template_pattern_is_compiled():
    assert hasattr(subject_string.Template.pattern, "finditer")
    assert subject_string.Template.pattern.flags & subject_string.Template.flags


def test_formatter_basic_positional_formatting():
    formatter = subject_string.Formatter()
    assert formatter.format("Hello, {}!", "World") == "Hello, World!"


def test_formatter_named_formatting():
    formatter = subject_string.Formatter()
    assert formatter.format("Hello, {name}!", name="World") == (
        "Hello, World!"
    )


def test_formatter_manual_positional_indices():
    formatter = subject_string.Formatter()
    assert formatter.format("{1} {0}", "first", "second") == (
        "second first"
    )


def test_formatter_automatic_positional_indices():
    formatter = subject_string.Formatter()
    assert formatter.format("{} {}", "one", "two") == "one two"


def test_formatter_format_specification():
    formatter = subject_string.Formatter()
    assert formatter.format("{:.2f}", 3.14159) == "3.14"
    assert formatter.format("{:05d}", 42) == "00042"


def test_formatter_conversions():
    formatter = subject_string.Formatter()
    assert formatter.format("{!s}", "hello") == "hello"
    assert formatter.format("{!r}", "hello") == "'hello'"
    assert formatter.format("{!a}", "café") == "'caf\\xe9'"


def test_formatter_attribute_access():
    class Person:
        def __init__(self):
            self.name = "Alice"

    formatter = subject_string.Formatter()
    assert formatter.format("{0.name}", Person()) == "Alice"


def test_formatter_item_access():
    formatter = subject_string.Formatter()
    assert formatter.format("{0[key]}", {"key": "value"}) == "value"


def test_formatter_nested_item_and_attribute_access():
    class Item:
        def __init__(self, value):
            self.value = value

    formatter = subject_string.Formatter()
    data = {"items": [Item("first"), Item("second")]}
    assert formatter.format("{0[items][1].value}", data) == "second"


def test_formatter_literal_braces():
    formatter = subject_string.Formatter()
    assert formatter.format("{{hello}}") == "{hello}"


def test_formatter_empty_format_string():
    formatter = subject_string.Formatter()
    assert formatter.format("") == ""


def test_formatter_literal_text_without_fields():
    formatter = subject_string.Formatter()
    assert formatter.format("plain text") == "plain text"


def test_formatter_missing_positional_argument_raises_index_error():
    formatter = subject_string.Formatter()
    with pytest.raises(IndexError):
        formatter.format("{}")


def test_formatter_missing_keyword_argument_raises_key_error():
    formatter = subject_string.Formatter()
    with pytest.raises(KeyError, match="missing"):
        formatter.format("{missing}")


def test_formatter_unknown_conversion_raises_value_error():
    formatter = subject_string.Formatter()
    with pytest.raises(ValueError, match="Unknown conversion specifier"):
        formatter.format("{!x}", "value")


def test_formatter_cannot_mix_automatic_and_manual_numbering():
    formatter = subject_string.Formatter()
    with pytest.raises(ValueError, match="cannot switch"):
        formatter.format("{} {0}", "value")


def test_formatter_cannot_mix_manual_and_automatic_numbering():
    formatter = subject_string.Formatter()
    with pytest.raises(ValueError, match="cannot switch"):
        formatter.format("{0} {}", "value")


def test_formatter_vformat():
    formatter = subject_string.Formatter()
    assert formatter.vformat(
        "{0} {name}",
        ("hello",),
        {"name": "world"},
    ) == "hello world"


def test_formatter_get_value_with_integer_key():
    formatter = subject_string.Formatter()
    assert formatter.get_value(0, ("value",), {}) == "value"


def test_formatter_get_value_with_string_key():
    formatter = subject_string.Formatter()
    assert formatter.get_value("key", (), {"key": "value"}) == "value"


def test_formatter_format_field():
    formatter = subject_string.Formatter()
    assert formatter.format_field(12.345, ".1f") == "12.3"
    assert formatter.format_field("hello", "") == "hello"


def test_formatter_convert_field():
    formatter = subject_string.Formatter()
    assert formatter.convert_field("hello", None) == "hello"
    assert formatter.convert_field("hello", "s") == "hello"
    assert formatter.convert_field("hello", "r") == "'hello'"
    assert formatter.convert_field("café", "a") == "'caf\\xe9'"


def test_formatter_parse_returns_expected_fields():
    formatter = subject_string.Formatter()
    parsed = list(formatter.parse("Hello {name}!"))
    assert parsed == [
        ("Hello ", "name", "", None),
        ("!", None, None, None),
    ]


def test_formatter_check_unused_args_default_does_not_raise():
    formatter = subject_string.Formatter()
    assert formatter.check_unused_args(set(), (), {}) is None


def test_formatter_custom_format_field():
    class CustomFormatter(subject_string.Formatter):
        def format_field(self, value, format_spec):
            if format_spec == "upper":
                return str(value).upper()
            return super().format_field(value, format_spec)

    formatter = CustomFormatter()
    assert formatter.format("{:upper}", "hello") == "HELLO"


def test_formatter_custom_check_unused_args():
    class StrictFormatter(subject_string.Formatter):
        def check_unused_args(self, used_args, args, kwargs):
            unused = set(range(len(args))) - used_args
            unused.update(set(kwargs) - used_args)
            if unused:
                raise ValueError("Unused arguments")

    formatter = StrictFormatter()
    assert formatter.format("{0}", "used") == "used"

    with pytest.raises(ValueError, match="Unused arguments"):
        formatter.format("{0}", "used", "unused")


def test_formatter_recursive_format_specification():
    formatter = subject_string.Formatter()
    assert formatter.format("{value:{width}}", value=42, width=5) == "   42"


def test_formatter_nested_format_spec_uses_automatic_indices():
    formatter = subject_string.Formatter()
    assert formatter.format("{:{}}", 42, 5) == "   42"


def test_formatter_format_specification_with_conversion():
    formatter = subject_string.Formatter()
    assert formatter.format("{!r:>10}", "hello") == "   'hello'"


def test_formatter_get_field_attribute_and_item_lookup():
    class Example:
        def __init__(self):
            self.data = {"value": 99}

    formatter = subject_string.Formatter()
    result, first = formatter.get_field("0.data[value]", (Example(),), {})
    assert result == 99
    assert first == 0


def test_formatter_format_with_unused_arguments_is_allowed_by_default():
    formatter = subject_string.Formatter()
    assert formatter.format("{0}", "used", "unused", extra="ignored") == (
        "used"
    )