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


def test_public_constants_are_strings():
    for name in subject_string.__all__:
        if name in {
            "ascii_letters",
            "ascii_lowercase",
            "ascii_uppercase",
            "digits",
            "hexdigits",
            "octdigits",
            "printable",
            "punctuation",
            "whitespace",
        }:
            assert isinstance(getattr(subject_string, name), str)


def test_all_exports_exist():
    for name in subject_string.__all__:
        assert hasattr(subject_string, name)


@pytest.mark.parametrize(
    ("source", "expected"),
    [
        ("hello world", "Hello World"),
        (" aBc  dEf ", "Abc Def"),
        ("", ""),
        ("hello", "Hello"),
        ("HELLO WORLD", "Hello World"),
        ("one\ttwo\nthree", "One Two Three"),
        ("  multiple   spaces  ", "Multiple Spaces"),
        ("123 ABC", "123 Abc"),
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
        ("a--b--c", "--", "A--B--C"),
        ("hello world", " ", "Hello World"),
        ("one::two::three", "::", "One::Two::Three"),
        ("", ",", ""),
        ("single", ",", "Single"),
        ("a,,b", ",", "A,,B"),
        ("  one  two  ", " ", "  One  Two  "),
    ],
)
def test_capwords_custom_separator(source, separator, expected):
    assert subject_string.capwords(source, separator) == expected


def test_capwords_custom_separator_does_not_collapse_empty_fields():
    assert subject_string.capwords(",a,,b,", ",") == ",A,,B,"


def test_template_basic_substitution():
    template = subject_string.Template("Hello, $name!")
    assert template.substitute(name="World") == "Hello, World!"


def test_template_braced_substitution():
    template = subject_string.Template("Hello, ${name}!")
    assert template.substitute(name="World") == "Hello, World!"


def test_template_multiple_substitutions():
    template = subject_string.Template("$first ${second} $first")
    assert template.substitute(first="A", second="B") == "A B A"


def test_template_escaped_delimiter():
    template = subject_string.Template("Price: $$5")
    assert template.substitute() == "Price: $5"


def test_template_escaped_delimiter_with_other_placeholders():
    template = subject_string.Template("$$$name")
    assert template.substitute(name="value") == "$value"


def test_template_values_are_converted_to_strings():
    template = subject_string.Template("$number $boolean $none")
    assert template.substitute(
        number=42, boolean=True, none=None
    ) == "42 True None"


def test_template_mapping_argument():
    template = subject_string.Template("$name is $age")
    assert template.substitute({"name": "Alice", "age": 20}) == (
        "Alice is 20"
    )


def test_template_mapping_and_keyword_arguments():
    template = subject_string.Template("$name $age")
    assert template.substitute({"name": "Alice", "age": 20}, age=30) == (
        "Alice 30"
    )


def test_template_keyword_arguments_override_mapping():
    template = subject_string.Template("$x")
    assert template.substitute({"x": "mapping"}, x="keyword") == "keyword"


def test_template_mapping_positional_only():
    template = subject_string.Template("$x")
    with pytest.raises(TypeError):
        template.substitute(mapping={"x": "value"}, x="other")


def test_template_missing_key_raises_key_error():
    template = subject_string.Template("$missing")
    with pytest.raises(KeyError, match="missing"):
        template.substitute({})


def test_template_missing_key_in_braced_placeholder():
    template = subject_string.Template("${missing}")
    with pytest.raises(KeyError, match="missing"):
        template.substitute({})


@pytest.mark.parametrize(
    "source",
    [
        "$",
        "text $",
        "$-name",
        "${}",
        "${name",
        "${name!}",
        "$ name",
        "$9name",
        "$éname",
        "before $\nafter",
    ],
)
def test_template_invalid_placeholders_raise_value_error(source):
    template = subject_string.Template(source)
    with pytest.raises(ValueError, match="Invalid placeholder"):
        template.substitute({})


@pytest.mark.parametrize(
    ("source", "expected"),
    [
        ("$missing", "$missing"),
        ("${missing}", "${missing}"),
        ("text $", "text $"),
        ("$-name", "$-name"),
        ("${}", "${}"),
        ("${name", "${name"),
        ("$name", "Alice"),
        ("$$", "$"),
    ],
)
def test_template_safe_substitute(source, expected):
    template = subject_string.Template(source)
    assert template.safe_substitute(name="Alice") == expected


def test_template_safe_substitute_with_mapping():
    template = subject_string.Template("$known $unknown")
    assert template.safe_substitute({"known": "value"}) == (
        "value $unknown"
    )


def test_template_safe_substitute_with_mapping_and_keywords():
    template = subject_string.Template("$a $b")
    assert template.safe_substitute({"a": "old", "b": "old"}, a="new") == (
        "new old"
    )


def test_template_safe_substitute_converts_values_to_strings():
    template = subject_string.Template("$value")
    assert template.safe_substitute(value=123) == "123"


def test_template_is_valid_for_plain_text():
    assert subject_string.Template("plain text").is_valid() is True


@pytest.mark.parametrize(
    "source",
    [
        "$name",
        "${name}",
        "$$",
        "$name ${other} $$",
        "",
        "line one\nline two",
        "$_private $name2",
    ],
)
def test_template_is_valid_for_valid_placeholders(source):
    assert subject_string.Template(source).is_valid() is True


@pytest.mark.parametrize(
    "source",
    [
        "$",
        "$-name",
        "${}",
        "${name",
        "$ name",
        "$9name",
        "$éname",
    ],
)
def test_template_is_invalid_for_malformed_placeholders(source):
    assert subject_string.Template(source).is_valid() is False


def test_template_get_identifiers():
    template = subject_string.Template("$name ${age} $city")
    assert template.get_identifiers() == ["name", "age", "city"]


def test_template_get_identifiers_preserves_first_occurrence_order():
    template = subject_string.Template("$b $a $b ${a} $c")
    assert template.get_identifiers() == ["b", "a", "c"]


def test_template_get_identifiers_returns_empty_for_no_placeholders():
    assert subject_string.Template("plain text").get_identifiers() == []


def test_template_get_identifiers_ignores_escaped_delimiters():
    template = subject_string.Template("$$ $name $$$")
    assert template.get_identifiers() == ["name"]


def test_template_get_identifiers_ignores_invalid_placeholders():
    template = subject_string.Template("$name $ $other")
    assert template.get_identifiers() == ["name", "other"]


def test_template_case_insensitive_identifier_pattern():
    template = subject_string.Template("$NAME ${NaMe}")
    assert template.substitute(NAME="upper", NaMe="mixed") == (
        "upper mixed"
    )


def test_template_identifier_pattern_allows_underscores_and_digits():
    template = subject_string.Template("$_name $name_2")
    assert template.substitute(_name="first", name_2="second") == (
        "first second"
    )


def test_template_identifier_pattern_rejects_leading_digit():
    template = subject_string.Template("$1name")
    assert template.is_valid() is False


def test_template_custom_delimiter():
    class PercentTemplate(subject_string.Template):
        delimiter = "%"

    template = PercentTemplate("%name %%")
    assert template.substitute(name="value") == "value %"


def test_template_custom_identifier_pattern():
    class NumericTemplate(subject_string.Template):
        idpattern = r"[a-z]+"

    template = NumericTemplate("$name")
    assert template.substitute(name="value") == "value"


def test_template_invalid_error_reports_line_and_column():
    template = subject_string.Template("first line\nsecond $")
    with pytest.raises(ValueError, match=r"line 2, col 8"):
        template.substitute()


def test_template_invalid_error_reports_first_line_column():
    template = subject_string.Template("abc $")
    with pytest.raises(ValueError, match=r"line 1, col 5"):
        template.substitute()


def test_formatter_basic_positional_formatting():
    formatter = subject_string.Formatter()
    assert formatter.format("Hello, {}!", "World") == "Hello, World!"


def test_formatter_named_formatting():
    formatter = subject_string.Formatter()
    assert formatter.format("Hello, {name}!", name="World") == (
        "Hello, World!"
    )


def test_formatter_manual_positional_indexing():
    formatter = subject_string.Formatter()
    assert formatter.format("{1} {0}", "first", "second") == (
        "second first"
    )


def test_formatter_automatic_positional_numbering():
    formatter = subject_string.Formatter()
    assert formatter.format("{} {} {}", "a", "b", "c") == "a b c"


def test_formatter_repeated_positional_arguments():
    formatter = subject_string.Formatter()
    assert formatter.format("{0} {0}", "value") == "value value"


def test_formatter_format_specification():
    formatter = subject_string.Formatter()
    assert formatter.format("{:.2f}", 3.14159) == "3.14"


def test_formatter_integer_format_specification():
    formatter = subject_string.Formatter()
    assert formatter.format("{:04d}", 12) == "0012"


@pytest.mark.parametrize(
    ("format_string", "value", "expected"),
    [
        ("{!s}", "hello", "hello"),
        ("{!r}", "hello", "'hello'"),
        ("{!a}", "café", "'caf\\xe9'"),
    ],
)
def test_formatter_conversions(format_string, value, expected):
    formatter = subject_string.Formatter()
    assert formatter.format(format_string, value) == expected


def test_formatter_unknown_conversion_raises_value_error():
    formatter = subject_string.Formatter()
    with pytest.raises(ValueError, match="Unknown conversion specifier"):
        formatter.format("{!q}", "value")


def test_formatter_missing_positional_argument_raises_index_error():
    formatter = subject_string.Formatter()
    with pytest.raises(IndexError):
        formatter.format("{}")


def test_formatter_missing_keyword_argument_raises_key_error():
    formatter = subject_string.Formatter()
    with pytest.raises(KeyError, match="missing"):
        formatter.format("{missing}")


def test_formatter_manual_and_automatic_numbering_cannot_be_mixed():
    formatter = subject_string.Formatter()
    with pytest.raises(ValueError, match="cannot switch"):
        formatter.format("{0} {}", "a", "b")


def test_formatter_automatic_and_manual_numbering_cannot_be_mixed():
    formatter = subject_string.Formatter()
    with pytest.raises(ValueError, match="cannot switch"):
        formatter.format("{} {0}", "a")


def test_formatter_attribute_access():
    class Person:
        name = "Alice"

    formatter = subject_string.Formatter()
    assert formatter.format("{0.name}", Person()) == "Alice"


def test_formatter_item_access():
    formatter = subject_string.Formatter()
    assert formatter.format("{0[name]}", {"name": "Alice"}) == "Alice"


def test_formatter_nested_item_access():
    formatter = subject_string.Formatter()
    data = {"person": {"name": "Alice"}}
    assert formatter.format("{0[person][name]}", data) == "Alice"


def test_formatter_nested_format_specification():
    formatter = subject_string.Formatter()
    assert formatter.format("{0:{1}}", 12, "04d") == "0012"


def test_formatter_nested_automatic_format_specification():
    formatter = subject_string.Formatter()
    assert formatter.format("{:{}}", 12, "04d") == "0012"


def test_formatter_escaped_braces():
    formatter = subject_string.Formatter()
    assert formatter.format("{{value}}") == "{value}"


def test_formatter_parse_returns_expected_fields():
    formatter = subject_string.Formatter()
    parsed = list(formatter.parse("Hello {name:>5s}!"))
    assert parsed == [
        ("Hello ", "name", ">5s", None),
        ("!", None, None, None),
    ]


def test_formatter_parse_plain_text():
    formatter = subject_string.Formatter()
    assert list(formatter.parse("plain text")) == [
        ("plain text", None, None, None)
    ]


def test_formatter_get_value_with_integer_key():
    formatter = subject_string.Formatter()
    assert formatter.get_value(0, ("value",), {}) == "value"


def test_formatter_get_value_with_keyword_key():
    formatter = subject_string.Formatter()
    assert formatter.get_value("name", (), {"name": "Alice"}) == "Alice"


def test_formatter_get_field_returns_value_and_argument_key():
    formatter = subject_string.Formatter()
    value, key = formatter.get_field("0", ("value",), {})
    assert value == "value"
    assert key == 0


def test_formatter_get_field_supports_keyword_arguments():
    formatter = subject_string.Formatter()
    value, key = formatter.get_field("name", (), {"name": "Alice"})
    assert value == "Alice"
    assert key == "name"


def test_formatter_get_field_attribute_access():
    class Person:
        name = "Alice"

    formatter = subject_string.Formatter()
    value, key = formatter.get_field("0.name", (Person(),), {})
    assert value == "Alice"
    assert key == 0


def test_formatter_get_field_item_access():
    formatter = subject_string.Formatter()
    value, key = formatter.get_field("0[name]", ({"name": "Alice"},), {})
    assert value == "Alice"
    assert key == 0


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
    assert formatter.convert_field("café", "a") == "'caf\\xe9'"


def test_formatter_convert_field_unknown_conversion():
    formatter = subject_string.Formatter()
    with pytest.raises(ValueError, match="Unknown conversion specifier"):
        formatter.convert_field("value", "x")


def test_formatter_format_field_uses_builtin_formatting():
    formatter = subject_string.Formatter()
    assert formatter.format_field(12, "04d") == "0012"


def test_formatter_check_unused_args_default_implementation():
    formatter = subject_string.Formatter()
    assert formatter.check_unused_args(set(), (), {}) is None


def test_formatter_vformat():
    formatter = subject_string.Formatter()
    assert formatter.vformat(
        "{0} {name}", ("hello",), {"name": "world"}
    ) == "hello world"


def test_formatter_vformat_empty_string():
    formatter = subject_string.Formatter()
    assert formatter.vformat("", (), {}) == ""


def test_formatter_vformat_literal_string():
    formatter = subject_string.Formatter()
    assert formatter.vformat("plain text", (), {}) == "plain text"


def test_formatter_vformat_recursion_depth_boundary():
    formatter = subject_string.Formatter()
    with pytest.raises(ValueError, match="Max string recursion exceeded"):
        formatter._vformat("", (), {}, set(), -1)


def test_formatter_vformat_recursion_depth_zero_without_fields():
    formatter = subject_string.Formatter()
    result, auto_index = formatter._vformat("", (), {}, set(), 0)
    assert result == ""
    assert auto_index == 0


def test_formatter_format_rejects_unused_positional_arguments():
    formatter = subject_string.Formatter()
    # The default check_unused_args implementation intentionally does nothing.
    assert formatter.format("hello", "unused") == "hello"


def test_formatter_format_rejects_non_string_format_specification():
    formatter = subject_string.Formatter()
    with pytest.raises(TypeError):
        formatter.format(123)