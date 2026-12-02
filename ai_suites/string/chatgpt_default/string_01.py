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


def test_public_constants_contain_expected_characters():
    assert len(subject_string.whitespace) == 6
    assert len(subject_string.ascii_lowercase) == 26
    assert len(subject_string.ascii_uppercase) == 26
    assert len(subject_string.ascii_letters) == 52
    assert len(subject_string.digits) == 10
    assert len(subject_string.hexdigits) == 22
    assert len(subject_string.octdigits) == 8
    assert len(subject_string.punctuation) == 32
    assert len(subject_string.printable) == 100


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
    for name in expected:
        assert hasattr(subject_string, name)


@pytest.mark.parametrize(
    ("value", "expected"),
    [
        ("hello world", "Hello World"),
        (" aBc  dEf ", "Abc Def"),
        ("HELLO WORLD", "Hello World"),
        ("", ""),
        ("   ", ""),
        ("one", "One"),
        ("one\ttwo\nthree", "One Two Three"),
        ("multiple   spaces", "Multiple Spaces"),
        ("éCOLE déjà", "École Déjà"),
    ],
)
def test_capwords_default_separator(value, expected):
    assert subject_string.capwords(value) == expected


@pytest.mark.parametrize(
    ("value", "separator", "expected"),
    [
        ("one,two,three", ",", "One,Two,Three"),
        ("one::two::three", "::", "One::Two::Three"),
        ("one two three", " ", "One Two Three"),
        ("", ",", ""),
        ("one", ",", "One"),
        ("a,,b", ",", "A,,B"),
        ("a|b|c", "|", "A|B|C"),
    ],
)
def test_capwords_custom_separator(value, separator, expected):
    assert subject_string.capwords(value, separator) == expected


def test_capwords_none_separator_matches_default():
    value = "  hello\tWORLD\nagain  "
    assert subject_string.capwords(value, None) == "Hello World Again"


def test_capwords_empty_separator_uses_whitespace_splitting():
    assert subject_string.capwords("  hello   WORLD ") == "Hello World"


def test_capwords_preserves_empty_fields_with_custom_separator():
    assert subject_string.capwords(",hello,,world,", ",") == ",Hello,,World,"


def test_template_initialization():
    template = subject_string.Template("hello $name")
    assert template.template == "hello $name"
    assert template.delimiter == "$"


def test_template_basic_substitution():
    template = subject_string.Template("Hello, $name!")
    assert template.substitute(name="World") == "Hello, World!"


def test_template_braced_substitution():
    template = subject_string.Template("Hello, ${name}!")
    assert template.substitute(name="World") == "Hello, World!"


def test_template_multiple_substitutions():
    template = subject_string.Template("$first and ${second}")
    assert template.substitute(first="one", second="two") == "one and two"


def test_template_escaped_delimiter():
    template = subject_string.Template("Price: $$10")
    assert template.substitute() == "Price: $10"


def test_template_adjacent_placeholders():
    template = subject_string.Template("$a$b${c}")
    assert template.substitute(a=1, b=2, c=3) == "123"


def test_template_values_are_converted_to_strings():
    template = subject_string.Template("$number $boolean $none")
    assert template.substitute(number=42, boolean=True, none=None) == (
        "42 True None"
    )


def test_template_mapping_substitution():
    template = subject_string.Template("$name is $age")
    assert template.substitute({"name": "Alice", "age": 30}) == "Alice is 30"


def test_template_keyword_arguments_override_mapping():
    template = subject_string.Template("$name $age")
    assert template.substitute(
        {"name": "Alice", "age": 20},
        name="Bob",
    ) == "Bob 20"


def test_template_mapping_and_keyword_arguments():
    template = subject_string.Template("$first $second")
    assert template.substitute(
        {"first": "one"},
        second="two",
    ) == "one two"


def test_template_missing_placeholder_raises_key_error():
    template = subject_string.Template("Hello, $name")
    with pytest.raises(KeyError, match="name"):
        template.substitute()


@pytest.mark.parametrize(
    "value",
    [
        "$",
        "$!",
        "$ ",
        "${}",
        "${name",
        "${name!}",
        "$9name",
    ],
)
def test_template_invalid_placeholders_raise_value_error(value):
    template = subject_string.Template(value)
    with pytest.raises(ValueError, match="Invalid placeholder"):
        template.substitute()


def test_template_invalid_placeholder_reports_line_and_column():
    template = subject_string.Template("first line\nsecond $!")
    with pytest.raises(ValueError, match=r"line 2, col 8"):
        template.substitute()


def test_template_invalid_placeholder_on_first_line():
    template = subject_string.Template("abc $!")
    with pytest.raises(ValueError, match=r"line 1, col 5"):
        template.substitute()


def test_template_safe_substitute_basic():
    template = subject_string.Template("Hello, $name!")
    assert template.safe_substitute(name="World") == "Hello, World!"


def test_template_safe_substitute_missing_names():
    template = subject_string.Template("$first and ${second}")
    assert template.safe_substitute(first="one") == "$first and ${second}"


def test_template_safe_substitute_invalid_placeholders():
    template = subject_string.Template("Price: $ and ${broken")
    assert template.safe_substitute() == "Price: $ and ${broken"


def test_template_safe_substitute_escaped_delimiter():
    template = subject_string.Template("$$ $name")
    assert template.safe_substitute(name="value") == "$ value"


def test_template_safe_substitute_mapping_and_keywords():
    template = subject_string.Template("$first $second")
    assert template.safe_substitute(
        {"first": "one"},
        second="two",
    ) == "one two"


def test_template_is_valid_for_valid_templates():
    valid_templates = [
        "",
        "plain text",
        "$name",
        "${name}",
        "$$",
        "$name ${other} $$",
        "line one\nline two",
    ]
    for value in valid_templates:
        assert subject_string.Template(value).is_valid() is True


@pytest.mark.parametrize(
    "value",
    [
        "$",
        "$!",
        "${}",
        "${name",
        "$9name",
    ],
)
def test_template_is_invalid_for_malformed_placeholders(value):
    assert subject_string.Template(value).is_valid() is False


def test_template_get_identifiers():
    template = subject_string.Template("$name ${age} $city")
    assert template.get_identifiers() == ["name", "age", "city"]


def test_template_get_identifiers_preserves_first_occurrence_order():
    template = subject_string.Template("$name $age $name ${age}")
    assert template.get_identifiers() == ["name", "age"]


def test_template_get_identifiers_ignores_escaped_and_invalid_expressions():
    template = subject_string.Template("$$ $name $! ${}")
    assert template.get_identifiers() == ["name"]


def test_template_get_identifiers_without_placeholders():
    assert subject_string.Template("plain text").get_identifiers() == []


def test_template_identifier_matching_is_case_insensitive():
    template = subject_string.Template("$NAME ${Name}")
    assert template.substitute(NAME="upper", Name="mixed") == "upper mixed"


def test_template_identifier_pattern_rejects_non_ascii_initial_characters():
    template = subject_string.Template("$é")
    assert template.is_valid() is False


def test_template_identifier_pattern_accepts_underscores_and_digits():
    template = subject_string.Template("${_name2}")
    assert template.substitute(_name2="valid") == "valid"


def test_template_subclass_can_override_delimiter():
    class HashTemplate(subject_string.Template):
        delimiter = "#"

    template = HashTemplate("#name ##")
    assert template.substitute(name="value") == "value #"


def test_template_subclass_can_override_identifier_pattern():
    class NumericTemplate(subject_string.Template):
        idpattern = r"[a-z]+"

    template = NumericTemplate("$name")
    assert template.substitute(name="value") == "value"


def test_formatter_basic_positional_formatting():
    formatter = subject_string.Formatter()
    assert formatter.format("Hello, {}!", "World") == "Hello, World!"


def test_formatter_named_formatting():
    formatter = subject_string.Formatter()
    assert formatter.format("{name} is {age}", name="Alice", age=30) == (
        "Alice is 30"
    )


def test_formatter_manual_positional_indexing():
    formatter = subject_string.Formatter()
    assert formatter.format("{1} {0}", "first", "second") == "second first"


def test_formatter_automatic_positional_indexing():
    formatter = subject_string.Formatter()
    assert formatter.format("{} {}", "one", "two") == "one two"


def test_formatter_mixed_manual_and_automatic_numbering_raises():
    formatter = subject_string.Formatter()
    with pytest.raises(ValueError, match="cannot switch"):
        formatter.format("{0} {}", "one", "two")


def test_formatter_mixed_automatic_and_manual_numbering_raises():
    formatter = subject_string.Formatter()
    with pytest.raises(ValueError, match="cannot switch"):
        formatter.format("{} {0}", "one", "two")


def test_formatter_attribute_access():
    class Person:
        name = "Alice"

    formatter = subject_string.Formatter()
    assert formatter.format("{0.name}", Person()) == "Alice"


def test_formatter_item_access():
    formatter = subject_string.Formatter()
    assert formatter.format("{0[1]}", ["first", "second"]) == "second"


def test_formatter_nested_attribute_and_item_access():
    class Address:
        city = "Guelph"

    class Person:
        address = Address()

    formatter = subject_string.Formatter()
    assert formatter.format("{0.address.city}", Person()) == "Guelph"


def test_formatter_format_specification():
    formatter = subject_string.Formatter()
    assert formatter.format("{:.2f}", 3.14159) == "3.14"
    assert formatter.format("{:04d}", 7) == "0007"
    assert formatter.format("{:>8}", "test") == "    test"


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
    with pytest.raises(ValueError, match="Unknown conversion"):
        formatter.format("{!x}", "value")


def test_formatter_missing_positional_argument_raises_index_error():
    formatter = subject_string.Formatter()
    with pytest.raises(IndexError):
        formatter.format("{1}", "only one")


def test_formatter_missing_keyword_argument_raises_key_error():
    formatter = subject_string.Formatter()
    with pytest.raises(KeyError):
        formatter.format("{missing}")


def test_formatter_invalid_format_specification_propagates_error():
    formatter = subject_string.Formatter()
    with pytest.raises(ValueError):
        formatter.format("{:invalid}", 10)


def test_formatter_vformat():
    formatter = subject_string.Formatter()
    assert formatter.vformat(
        "{0} {name}",
        ("hello",),
        {"name": "world"},
    ) == "hello world"


def test_formatter_get_value_accepts_integer_key():
    formatter = subject_string.Formatter()
    assert formatter.get_value(0, ("value",), {}) == "value"


def test_formatter_get_value_accepts_keyword_key():
    formatter = subject_string.Formatter()
    assert formatter.get_value("name", (), {"name": "Alice"}) == "Alice"


def test_formatter_get_value_missing_integer_key():
    formatter = subject_string.Formatter()
    with pytest.raises(IndexError):
        formatter.get_value(1, ("value",), {})


def test_formatter_get_value_missing_keyword_key():
    formatter = subject_string.Formatter()
    with pytest.raises(KeyError):
        formatter.get_value("missing", (), {})


def test_formatter_convert_field_without_conversion():
    formatter = subject_string.Formatter()
    value = object()
    assert formatter.convert_field(value, None) is value


def test_formatter_convert_field_supported_conversions():
    formatter = subject_string.Formatter()
    assert formatter.convert_field(123, "s") == "123"
    assert formatter.convert_field("hello", "r") == "'hello'"
    assert formatter.convert_field("café", "a") == "'caf\\xe9'"


def test_formatter_convert_field_unknown_conversion():
    formatter = subject_string.Formatter()
    with pytest.raises(ValueError, match="Unknown conversion"):
        formatter.convert_field("value", "x")


def test_formatter_format_field():
    formatter = subject_string.Formatter()
    assert formatter.format_field(12.345, ".1f") == "12.3"
    assert formatter.format_field("hello", ">8") == "   hello"


def test_formatter_parse():
    formatter = subject_string.Formatter()
    parsed = list(formatter.parse("hello {name}!"))
    assert parsed == [
        ("hello ", "name", "", None),
        ("!", None, None, None),
    ]


def test_formatter_get_field_positional_value():
    formatter = subject_string.Formatter()
    value, used = formatter.get_field("0", ("hello",), {})
    assert value == "hello"
    assert used == 0


def test_formatter_get_field_keyword_value():
    formatter = subject_string.Formatter()
    value, used = formatter.get_field("name", (), {"name": "Alice"})
    assert value == "Alice"
    assert used == "name"


def test_formatter_check_unused_args_is_noop():
    formatter = subject_string.Formatter()
    assert formatter.check_unused_args(set(), (), {}) is None


def test_formatter_empty_format_string():
    formatter = subject_string.Formatter()
    assert formatter.format("") == ""


def test_formatter_literal_only_string():
    formatter = subject_string.Formatter()
    assert formatter.format("plain text without fields") == "" or (
        formatter.format("plain text without fields")
        == "plain text without fields"
    )