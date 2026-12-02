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


def test_public_constants_are_strings():
    names = [
        "whitespace",
        "ascii_lowercase",
        "ascii_uppercase",
        "ascii_letters",
        "digits",
        "hexdigits",
        "octdigits",
        "punctuation",
        "printable",
    ]
    for name in names:
        assert isinstance(getattr(subject_string, name), str)


def test_ascii_character_sets_have_expected_lengths():
    assert len(subject_string.whitespace) == 6
    assert len(subject_string.ascii_lowercase) == 26
    assert len(subject_string.ascii_uppercase) == 26
    assert len(subject_string.ascii_letters) == 52
    assert len(subject_string.digits) == 10
    assert len(subject_string.hexdigits) == 22
    assert len(subject_string.octdigits) == 8
    assert len(subject_string.punctuation) == 32
    assert len(subject_string.printable) == 100


def test_ascii_character_sets_have_no_duplicates():
    for name in [
        "whitespace",
        "ascii_lowercase",
        "ascii_uppercase",
        "ascii_letters",
        "digits",
        "hexdigits",
        "octdigits",
        "punctuation",
        "printable",
    ]:
        value = getattr(subject_string, name)
        assert len(set(value)) == len(value)


def test_all_printable_characters_are_ascii():
    assert all(ord(char) < 128 for char in subject_string.printable)


def test_public_all_exports_expected_names():
    assert subject_string.__all__ == [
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
    ]


@pytest.mark.parametrize(
    ("value", "expected"),
    [
        ("hello world", "Hello World"),
        (" aBc  dEf ", "Abc Def"),
        ("HELLO WORLD", "Hello World"),
        ("one", "One"),
        ("", ""),
        ("   ", ""),
        ("\talpha\nbeta\r", "Alpha Beta"),
        ("multiple\t \nspaces", "Multiple Spaces"),
        ("123 abc", "123 Abc"),
        ("éCOLE", "École"),
    ],
)
def test_capwords_default_separator(value, expected):
    assert subject_string.capwords(value) == expected


def test_capwords_none_separator_matches_default():
    assert subject_string.capwords("  aBc\t dEf\n", None) == "Abc Def"


@pytest.mark.parametrize(
    ("value", "separator", "expected"),
    [
        ("one,two,THREE", ",", "One,Two,Three"),
        ("a--b--C", "--", "A--B--C"),
        (" one  two ", " ", "One  Two"),
        ("", ",", ""),
        ("a,b,", ",", "A,B,"),
        ("x::y::z", "::", "X::Y::Z"),
    ],
)
def test_capwords_custom_separator(value, separator, expected):
    assert subject_string.capwords(value, separator) == expected


def test_capwords_separator_that_is_empty_uses_space():
    assert subject_string.capwords(" hello   WORLD ", "") == "Hello World"


def test_capwords_non_string_input_raises_attribute_error():
    with pytest.raises(AttributeError):
        subject_string.capwords(123)


def test_template_basic_named_substitution():
    template = subject_string.Template("Hello, $name!")
    assert template.substitute(name="Alice") == "Hello, Alice!"


def test_template_braced_substitution():
    template = subject_string.Template("Hello, ${name}!")
    assert template.substitute({"name": "Bob"}) == "Hello, Bob!"


def test_template_multiple_substitutions():
    template = subject_string.Template("$first ${second} $first")
    assert template.substitute(first="A", second="B") == "A B A"


def test_template_escaped_delimiter():
    template = subject_string.Template("Price: $$5")
    assert template.substitute() == "Price: $5"


def test_template_empty_template():
    template = subject_string.Template("")
    assert template.substitute() == ""
    assert template.safe_substitute() == ""
    assert template.is_valid()
    assert template.get_identifiers() == []


def test_template_without_placeholders():
    template = subject_string.Template("plain text")
    assert template.substitute() == "plain text"
    assert template.is_valid()
    assert template.get_identifiers() == []


def test_template_substitution_converts_values_to_strings():
    template = subject_string.Template("$number $boolean $none")
    assert template.substitute(
        number=42,
        boolean=True,
        none=None,
    ) == "42 True None"


def test_template_mapping_argument():
    template = subject_string.Template("$name is $age")
    assert template.substitute({"name": "Sam", "age": 12}) == "Sam is 12"


def test_template_keyword_arguments_override_mapping():
    template = subject_string.Template("$name $age")
    assert template.substitute(
        {"name": "Original", "age": 10},
        name="Override",
    ) == "Override 10"


def test_template_positional_only_mapping_argument():
    template = subject_string.Template("$name")
    assert template.substitute({"name": "Alice"}) == "Alice"


def test_template_missing_key_raises_key_error():
    template = subject_string.Template("Hello, $name!")
    with pytest.raises(KeyError, match="name"):
        template.substitute()


def test_template_missing_braced_key_raises_key_error():
    template = subject_string.Template("Hello, ${name}!")
    with pytest.raises(KeyError, match="name"):
        template.substitute({})


@pytest.mark.parametrize(
    "template_text",
    [
        "$",
        "Price: $5",
        "${}",
        "${name",
        "$-name",
        "$ name",
        "$.name",
        "$éname",
    ],
)
def test_template_invalid_placeholders_raise_value_error(template_text):
    template = subject_string.Template(template_text)
    with pytest.raises(ValueError, match="Invalid placeholder"):
        template.substitute()


def test_template_invalid_placeholder_reports_line_and_column():
    template = subject_string.Template("first line\nsecond $")
    with pytest.raises(
        ValueError,
        match=r"line 2, col 8",
    ):
        template.substitute()


def test_template_invalid_placeholder_on_first_line():
    template = subject_string.Template("abc $")
    with pytest.raises(ValueError, match=r"line 1, col 5"):
        template.substitute()


def test_template_safe_substitute_preserves_missing_placeholders():
    template = subject_string.Template("$name and ${other}")
    assert template.safe_substitute(name="Alice") == "Alice and ${other}"


def test_template_safe_substitute_preserves_invalid_placeholders():
    template = subject_string.Template("Price: $5 and ${broken")
    assert template.safe_substitute() == "Price: $5 and ${broken"


def test_template_safe_substitute_replaces_available_values():
    template = subject_string.Template("$first $missing $second")
    assert template.safe_substitute(
        {"first": 1, "second": 2}
    ) == "1 $missing 2"


def test_template_safe_substitute_handles_escaped_delimiters():
    template = subject_string.Template("$$ $name")
    assert template.safe_substitute(name="value") == "$ value"


def test_template_identifier_extraction():
    template = subject_string.Template("$name ${age} $city")
    assert template.get_identifiers() == ["name", "age", "city"]


def test_template_identifier_extraction_removes_duplicates():
    template = subject_string.Template("$name ${name} $age $name")
    assert template.get_identifiers() == ["name", "age"]


def test_template_identifier_extraction_ignores_escaped_delimiters():
    template = subject_string.Template("$$ $name")
    assert template.get_identifiers() == ["name"]


def test_template_identifier_extraction_ignores_invalid_placeholders():
    template = subject_string.Template("$name $5")
    assert template.get_identifiers() == ["name"]


def test_template_is_valid_for_named_and_braced_placeholders():
    template = subject_string.Template("$name ${other} $$")
    assert template.is_valid() is True


def test_template_is_valid_for_plain_text():
    assert subject_string.Template("plain text").is_valid() is True


def test_template_is_invalid_for_malformed_placeholder():
    assert subject_string.Template("invalid $5").is_valid() is False


def test_template_is_invalid_for_bare_delimiter():
    assert subject_string.Template("invalid $").is_valid() is False


def test_template_identifier_pattern_accepts_underscores_and_digits():
    template = subject_string.Template("$_name $item2 ${_value3}")
    assert template.get_identifiers() == ["_name", "item2", "_value3"]


def test_template_identifier_pattern_rejects_leading_digit():
    template = subject_string.Template("$2name")
    assert template.is_valid() is False


def test_template_identifier_pattern_rejects_non_ascii_initial_letter():
    template = subject_string.Template("$éclair")
    assert template.is_valid() is False


def test_template_identifier_matching_is_case_insensitive():
    template = subject_string.Template("$NAME")
    assert template.substitute(NAME="Alice") == "Alice"


def test_template_delimiter_class_attribute():
    assert subject_string.Template.delimiter == "$"


def test_template_custom_delimiter():
    class PercentTemplate(subject_string.Template):
        delimiter = "%"

    template = PercentTemplate("%name %%")
    assert template.substitute(name="Alice") == "Alice %"


def test_template_custom_identifier_pattern():
    class NumericTemplate(subject_string.Template):
        idpattern = r"[a-z]+"

    template = NumericTemplate("$name")
    assert template.substitute(name="Alice") == "Alice"


def test_template_custom_pattern():
    import re

    class CustomTemplate(subject_string.Template):
        pattern = re.compile(
            r"""
            @(?:
                (?P<escaped>@)
                |
                (?P<named>[a-z]+)
                |
                (?P<braced>)
                |
                (?P<invalid>)
            )
            """,
            re.VERBOSE,
        )

    template = CustomTemplate("@name @@")
    assert template.substitute(name="Alice") == "Alice @"


def test_formatter_basic_positional_formatting():
    formatter = subject_string.Formatter()
    assert formatter.format("Hello, {}!", "Alice") == "Hello, Alice!"


def test_formatter_named_formatting():
    formatter = subject_string.Formatter()
    assert formatter.format("Hello, {name}!", name="Bob") == "Hello, Bob!"


def test_formatter_manual_positional_indexing():
    formatter = subject_string.Formatter()
    assert formatter.format("{1}, {0}", "first", "second") == "second, first"


def test_formatter_automatic_positional_indexing():
    formatter = subject_string.Formatter()
    assert formatter.format("{} {} {}", "a", "b", "c") == "a b c"


def test_formatter_mixed_named_and_positional_fields():
    formatter = subject_string.Formatter()
    assert formatter.format("{0} {name}", "Alice", name="Bob") == "Alice Bob"


def test_formatter_format_specification():
    formatter = subject_string.Formatter()
    assert formatter.format("{:.2f}", 3.14159) == "3.14"
    assert formatter.format("{:05d}", 42) == "00042"


def test_formatter_conversion_flags():
    formatter = subject_string.Formatter()
    value = "hello"
    assert formatter.format("{!s}", value) == "hello"
    assert formatter.format("{!r}", value) == "'hello'"
    assert formatter.format("{!a}", value) == "'hello'"


def test_formatter_unknown_conversion_raises_value_error():
    formatter = subject_string.Formatter()
    with pytest.raises(ValueError, match="Unknown conversion specifier"):
        formatter.format("{!q}", "value")


def test_formatter_missing_positional_argument_raises_index_error():
    formatter = subject_string.Formatter()
    with pytest.raises(IndexError):
        formatter.format("{}")


def test_formatter_missing_named_argument_raises_key_error():
    formatter = subject_string.Formatter()
    with pytest.raises(KeyError):
        formatter.format("{name}")


def test_formatter_mixed_automatic_and_manual_numbering_raises():
    formatter = subject_string.Formatter()
    with pytest.raises(ValueError, match="cannot switch"):
        formatter.format("{} {0}", "value")

    with pytest.raises(ValueError, match="cannot switch"):
        formatter.format("{0} {}", "value")


def test_formatter_attribute_access():
    formatter = subject_string.Formatter()

    class Person:
        name = "Alice"

    assert formatter.format("{0.name}", Person()) == "Alice"


def test_formatter_item_access():
    formatter = subject_string.Formatter()
    assert formatter.format("{0[1]}", ["first", "second"]) == "second"


def test_formatter_nested_attribute_and_item_access():
    formatter = subject_string.Formatter()

    class Address:
        city = "Guelph"

    person = {"address": Address()}
    assert formatter.format("{0[address].city}", person) == "Guelph"


def test_formatter_nested_format_specification():
    formatter = subject_string.Formatter()
    assert formatter.format("{0:{1}}", 12, "04d") == "0012"


def test_formatter_escaped_braces():
    formatter = subject_string.Formatter()
    assert formatter.format("{{hello}}") == "{hello}"


def test_formatter_literal_text_without_fields():
    formatter = subject_string.Formatter()
    assert formatter.format("plain text") == "plain text"


def test_formatter_empty_format_string():
    formatter = subject_string.Formatter()
    assert formatter.format("") == ""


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
    assert formatter.get_value("name", (), {"name": "Alice"}) == "Alice"


def test_formatter_get_value_missing_positional_key():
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


def test_formatter_convert_field_string_conversion():
    formatter = subject_string.Formatter()
    assert formatter.convert_field(123, "s") == "123"


def test_formatter_convert_field_repr_conversion():
    formatter = subject_string.Formatter()
    assert formatter.convert_field("hello", "r") == "'hello'"


def test_formatter_convert_field_ascii_conversion():
    formatter = subject_string.Formatter()
    assert formatter.convert_field("café", "a") == "'caf\\xe9'"


def test_formatter_convert_field_invalid_conversion():
    formatter = subject_string.Formatter()
    with pytest.raises(ValueError, match="Unknown conversion specifier"):
        formatter.convert_field("value", "x")


def test_formatter_format_field():
    formatter = subject_string.Formatter()
    assert formatter.format_field(42, "04d") == "0042"
    assert formatter.format_field("hello", ">10") == "     hello"


def test_formatter_parse_returns_expected_fields():
    formatter = subject_string.Formatter()
    parsed = list(formatter.parse("Hello {name}!"))
    assert parsed == [
        ("Hello ", "name", "", None),
        ("!", None, None, None),
    ]


def test_formatter_parse_literal_only():
    formatter = subject_string.Formatter()
    assert list(formatter.parse("plain")) == [
        ("plain", None, None, None)
    ]


def test_formatter_check_unused_args_is_noop():
    formatter = subject_string.Formatter()
    assert formatter.check_unused_args(set(), (), {}) is None


def test_formatter_vformat_ignores_unused_arguments():
    formatter = subject_string.Formatter()
    assert formatter.vformat("hello", ("unused",), {}) == "hello"


def test_formatter_recursion_depth_boundary():
    formatter = subject_string.Formatter()
    with pytest.raises(ValueError, match="Max string recursion exceeded"):
        formatter._vformat("", (), {}, set(), -1)


def test_formatter_custom_subclass_can_override_format_field():
    class UpperFormatter(subject_string.Formatter):
        def format_field(self, value, format_spec):
            return super().format_field(value, format_spec).upper()

    formatter = UpperFormatter()
    assert formatter.format("Hello {name}", name="world") == "Hello WORLD"


def test_formatter_custom_subclass_can_override_get_value():
    class DefaultFormatter(subject_string.Formatter):
        def get_value(self, key, args, kwargs):
            try:
                return super().get_value(key, args, kwargs)
            except KeyError:
                return "default"

    formatter = DefaultFormatter()
    assert formatter.format("{missing}",) == "default"