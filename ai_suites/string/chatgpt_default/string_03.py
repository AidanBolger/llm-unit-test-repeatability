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
    assert subject_string.punctuation == (
        r"""!"#$%&'()*+,-./:;<=>?@[\]^_`{|}~"""
    )


def test_printable_constant():
    expected = (
        subject_string.digits
        + subject_string.ascii_letters
        + subject_string.punctuation
        + subject_string.whitespace
    )
    assert subject_string.printable == expected
    assert len(subject_string.printable) == 100
    assert len(set(subject_string.printable)) == 100


def test_all_public_constants_contain_expected_characters():
    assert all(c in subject_string.whitespace for c in " \t\n\r\v\f")
    assert all(c in subject_string.ascii_lowercase for c in "abcdefghijklmnopqrstuvwxyz")
    assert all(c in subject_string.ascii_uppercase for c in "ABCDEFGHIJKLMNOPQRSTUVWXYZ")
    assert all(c in subject_string.digits for c in "0123456789")
    assert all(c in subject_string.hexdigits for c in "0123456789abcdefABCDEF")
    assert all(c in subject_string.octdigits for c in "01234567")


def test_all_exports():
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
        ("   ", ""),
        ("hello", "Hello"),
        ("HELLO WORLD", "Hello World"),
        ("one\ttwo\nthree", "One Two Three"),
        ("multiple   spaces", "Multiple Spaces"),
        ("123 abc", "123 Abc"),
        ("éCOLE", "École"),
    ],
)
def test_capwords_default_separator(value, expected):
    assert subject_string.capwords(value) == expected


@pytest.mark.parametrize(
    ("value", "separator", "expected"),
    [
        ("hello-world", "-", "Hello-World"),
        ("one::two::three", "::", "One::Two::Three"),
        ("a,b,c", ",", "A,B,C"),
        ("one two three", " ", "One Two Three"),
        ("", "-", ""),
        ("--hello--world--", "--", "--Hello--World--"),
        ("a,,b", ",", "A,,B"),
    ],
)
def test_capwords_custom_separator(value, separator, expected):
    assert subject_string.capwords(value, separator) == expected


def test_capwords_none_separator():
    assert subject_string.capwords("  hello   world  ", None) == "Hello World"


def test_capwords_empty_separator():
    assert subject_string.capwords("hello world", "") == "Hello World"


def test_capwords_non_string_input_raises():
    with pytest.raises(AttributeError):
        subject_string.capwords(123)


def test_template_basic_named_substitution():
    template = subject_string.Template("Hello, $name!")
    assert template.substitute(name="Alice") == "Hello, Alice!"


def test_template_braced_substitution():
    template = subject_string.Template("Hello, ${name}!")
    assert template.substitute(name="Bob") == "Hello, Bob!"


def test_template_multiple_substitutions():
    template = subject_string.Template("$first $second $first")
    assert template.substitute(first="one", second="two") == "one two one"


def test_template_escaped_delimiter():
    template = subject_string.Template("Cost: $$100")
    assert template.substitute() == "Cost: $100"


def test_template_mixed_substitutions():
    template = subject_string.Template("$$$name and ${other}")
    assert template.substitute(name="A", other="B") == "$A and B"


def test_template_values_are_converted_to_strings():
    template = subject_string.Template("$number $flag $none")
    assert template.substitute(number=42, flag=True, none=None) == "42 True None"


def test_template_mapping_argument():
    template = subject_string.Template("$name is $age")
    assert template.substitute({"name": "Alice", "age": 20}) == "Alice is 20"


def test_template_keyword_arguments_override_mapping():
    template = subject_string.Template("$name $city")
    assert template.substitute(
        {"name": "Alice", "city": "Paris"},
        name="Bob",
    ) == "Bob Paris"


def test_template_missing_key_raises_key_error():
    template = subject_string.Template("Hello, $name!")
    with pytest.raises(KeyError, match="name"):
        template.substitute()


def test_template_safe_substitute_missing_key():
    template = subject_string.Template("Hello, $name!")
    assert template.safe_substitute() == "Hello, $name!"


def test_template_safe_substitute_preserves_invalid_expressions():
    template = subject_string.Template("Hello $name and $!")
    assert template.safe_substitute(name="Alice") == "Hello Alice and $!"


def test_template_safe_substitute_escaped_delimiter():
    template = subject_string.Template("$$ and $$$name")
    assert template.safe_substitute(name="Alice") == "$ and $Alice"


@pytest.mark.parametrize(
    "value",
    [
        "$",
        "$!",
        "$-name",
        "${}",
        "${name",
        "$ name",
        "$9name",
    ],
)
def test_template_invalid_placeholders_raise_value_error(value):
    template = subject_string.Template(value)
    with pytest.raises(ValueError, match="Invalid placeholder"):
        template.substitute()


@pytest.mark.parametrize(
    "value",
    [
        "$",
        "$!",
        "$-name",
        "${}",
        "${name",
        "$ name",
        "$9name",
    ],
)
def test_template_invalid_placeholders_are_safe(value):
    template = subject_string.Template(value)
    assert template.safe_substitute() == value


def test_template_invalid_placeholder_reports_line_and_column():
    template = subject_string.Template("first\nsecond $!")
    with pytest.raises(ValueError, match=r"line 2, col 8"):
        template.substitute()


def test_template_invalid_placeholder_on_first_line():
    template = subject_string.Template("abc $!")
    with pytest.raises(ValueError, match=r"line 1, col 5"):
        template.substitute()


def test_template_is_valid_with_named_placeholders():
    assert subject_string.Template("$name ${other}").is_valid() is True


def test_template_is_valid_with_escaped_delimiter():
    assert subject_string.Template("$$").is_valid() is True


def test_template_is_valid_without_placeholders():
    assert subject_string.Template("plain text").is_valid() is True


def test_template_is_invalid_with_malformed_placeholder():
    assert subject_string.Template("$!").is_valid() is False


def test_template_get_identifiers():
    template = subject_string.Template("$name ${age} $city")
    assert template.get_identifiers() == ["name", "age", "city"]


def test_template_get_identifiers_preserves_first_occurrence_order():
    template = subject_string.Template("$name $age $name ${age} $city")
    assert template.get_identifiers() == ["name", "age", "city"]


def test_template_get_identifiers_empty():
    assert subject_string.Template("plain text $$").get_identifiers() == []


def test_template_get_identifiers_with_invalid_placeholder():
    assert subject_string.Template("$name $!").get_identifiers() == ["name"]


def test_template_identifier_pattern():
    template = subject_string.Template("$_name ${name_123} $abc9")
    assert template.substitute(
        _name="first",
        name_123="second",
        abc9="third",
    ) == "first second third"


def test_template_rejects_identifiers_starting_with_digits():
    template = subject_string.Template("$1name")
    assert template.is_valid() is False


def test_template_identifier_matching_is_case_insensitive():
    template = subject_string.Template("$NAME")
    assert template.substitute(NAME="Alice") == "Alice"


def test_template_braced_identifier_matching():
    template = subject_string.Template("${_private123}")
    assert template.substitute(_private123="value") == "value"


def test_template_custom_delimiter():
    class PercentTemplate(subject_string.Template):
        delimiter = "%"

    template = PercentTemplate("%name %%")
    assert template.substitute(name="Alice") == "Alice %"


def test_template_custom_identifier_pattern():
    class CustomTemplate(subject_string.Template):
        idpattern = r"[a-z]+"

    template = CustomTemplate("$name")
    assert template.substitute(name="Alice") == "Alice"


def test_template_custom_braced_identifier_pattern():
    class CustomTemplate(subject_string.Template):
        idpattern = r"[a-z]+"
        braceidpattern = r"[a-z]+[0-9]+"

    template = CustomTemplate("${name123}")
    assert template.substitute(name123="value") == "value"


def test_template_custom_pattern():
    class CustomTemplate(subject_string.Template):
        pattern = r"""
            %(?:
                (?P<escaped>%)
                |
                (?P<named>[a-z]+)
                |
                (?P<braced>[a-z]+)
                |
                (?P<invalid>)
            )
        """

    template = CustomTemplate("%name %%")
    assert template.substitute(name="Alice") == "Alice %"


def test_template_stores_original_template():
    source = "Hello, $name"
    template = subject_string.Template(source)
    assert template.template == source


def test_formatter_basic_positional_formatting():
    formatter = subject_string.Formatter()
    assert formatter.format("Hello, {}!", "Alice") == "Hello, Alice!"


def test_formatter_manual_positional_formatting():
    formatter = subject_string.Formatter()
    assert formatter.format("{1} {0}", "first", "second") == "second first"


def test_formatter_keyword_formatting():
    formatter = subject_string.Formatter()
    assert formatter.format("{name} is {age}", name="Alice", age=20) == (
        "Alice is 20"
    )


def test_formatter_mixed_positional_and_keyword_formatting():
    formatter = subject_string.Formatter()
    assert formatter.format("{0} {name}", "Alice", name="Bob") == "Alice Bob"


def test_formatter_automatic_numbering():
    formatter = subject_string.Formatter()
    assert formatter.format("{} {} {}", "a", "b", "c") == "a b c"


def test_formatter_empty_format_string():
    formatter = subject_string.Formatter()
    assert formatter.format("") == ""


def test_formatter_literal_only_format_string():
    formatter = subject_string.Formatter()
    assert formatter.format("plain text") == "plain text"


def test_formatter_escaped_braces():
    formatter = subject_string.Formatter()
    assert formatter.format("{{hello}}") == "{hello}"


def test_formatter_conversion_string():
    formatter = subject_string.Formatter()
    assert formatter.format("{0!s}", 123) == "123"


def test_formatter_conversion_repr():
    formatter = subject_string.Formatter()
    assert formatter.format("{0!r}", "hello") == "'hello'"


def test_formatter_conversion_ascii():
    formatter = subject_string.Formatter()
    assert formatter.format("{0!a}", "café") == "'caf\\xe9'"


def test_formatter_unknown_conversion_raises_value_error():
    formatter = subject_string.Formatter()
    with pytest.raises(ValueError, match="Unknown conversion specifier"):
        formatter.format("{0!x}", "value")


def test_formatter_integer_format_specification():
    formatter = subject_string.Formatter()
    assert formatter.format("{:04d}", 7) == "0007"


def test_formatter_float_format_specification():
    formatter = subject_string.Formatter()
    assert formatter.format("{:.2f}", 3.14159) == "3.14"


def test_formatter_alignment_and_width():
    formatter = subject_string.Formatter()
    assert formatter.format("{:>8}", "hi") == "      hi"


def test_formatter_attribute_access():
    class Person:
        name = "Alice"

    formatter = subject_string.Formatter()
    assert formatter.format("{0.name}", Person()) == "Alice"


def test_formatter_item_access():
    formatter = subject_string.Formatter()
    assert formatter.format("{0[1]}", ["a", "b", "c"]) == "b"


def test_formatter_keyword_item_access():
    formatter = subject_string.Formatter()
    assert formatter.format("{data[key]}", data={"key": "value"}) == "value"


def test_formatter_nested_attribute_and_item_access():
    class Item:
        def __init__(self, value):
            self.value = value

    formatter = subject_string.Formatter()
    data = {"items": [Item("result")]}
    assert formatter.format("{data[items][0].value}", data=data) == "result"


def test_formatter_nested_format_specification():
    formatter = subject_string.Formatter()
    assert formatter.format("{value:{width}}", value=7, width=3) == "  7"


def test_formatter_conversion_and_format_specification():
    formatter = subject_string.Formatter()
    assert formatter.format("{0!r:>10}", "hi") == "      'hi'"


def test_formatter_missing_positional_argument():
    formatter = subject_string.Formatter()
    with pytest.raises(IndexError):
        formatter.format("{}")


def test_formatter_missing_keyword_argument():
    formatter = subject_string.Formatter()
    with pytest.raises(KeyError, match="missing"):
        formatter.format("{missing}")


def test_formatter_missing_attribute():
    formatter = subject_string.Formatter()
    with pytest.raises(AttributeError):
        formatter.format("{0.missing}", object())


def test_formatter_missing_item():
    formatter = subject_string.Formatter()
    with pytest.raises(KeyError):
        formatter.format("{0[missing]}", {})


def test_formatter_cannot_mix_automatic_and_manual_numbering():
    formatter = subject_string.Formatter()
    with pytest.raises(ValueError, match="cannot switch"):
        formatter.format("{} {0}", "value")


def test_formatter_cannot_switch_from_manual_to_automatic_numbering():
    formatter = subject_string.Formatter()
    with pytest.raises(ValueError, match="cannot switch"):
        formatter.format("{0} {}", "value")


def test_formatter_out_of_range_positional_index():
    formatter = subject_string.Formatter()
    with pytest.raises(IndexError):
        formatter.format("{2}", "a", "b")


def test_formatter_parse_returns_parser_tuples():
    formatter = subject_string.Formatter()
    parsed = list(formatter.parse("hello {name}!"))
    assert parsed == [
        ("hello ", "name", "", None),
        ("!", None, None, None),
    ]


def test_formatter_parse_literal_string():
    formatter = subject_string.Formatter()
    assert list(formatter.parse("plain text")) == [
        ("plain text", None, None, None)
    ]


def test_formatter_vformat():
    formatter = subject_string.Formatter()
    assert formatter.vformat("{0} {name}", ("hello",), {"name": "world"}) == (
        "hello world"
    )


def test_formatter_get_value_with_integer_key():
    formatter = subject_string.Formatter()
    assert formatter.get_value(0, ("value",), {}) == "value"


def test_formatter_get_value_with_string_key():
    formatter = subject_string.Formatter()
    assert formatter.get_value("name", (), {"name": "Alice"}) == "Alice"


def test_formatter_get_value_missing_integer_key():
    formatter = subject_string.Formatter()
    with pytest.raises(IndexError):
        formatter.get_value(1, ("value",), {})


def test_formatter_get_value_missing_string_key():
    formatter = subject_string.Formatter()
    with pytest.raises(KeyError):
        formatter.get_value("name", (), {})


def test_formatter_convert_field_without_conversion():
    formatter = subject_string.Formatter()
    value = object()
    assert formatter.convert_field(value, None) is value


def test_formatter_convert_field_string():
    formatter = subject_string.Formatter()
    assert formatter.convert_field(123, "s") == "123"


def test_formatter_convert_field_repr():
    formatter = subject_string.Formatter()
    assert formatter.convert_field("hello", "r") == "'hello'"


def test_formatter_convert_field_ascii():
    formatter = subject_string.Formatter()
    assert formatter.convert_field("café", "a") == "'caf\\xe9'"


def test_formatter_convert_field_invalid_conversion():
    formatter = subject_string.Formatter()
    with pytest.raises(ValueError, match="Unknown conversion specifier"):
        formatter.convert_field("value", "x")


def test_formatter_format_field():
    formatter = subject_string.Formatter()
    assert formatter.format_field(12, "04d") == "0012"


def test_formatter_check_unused_args_default_is_noop():
    formatter = subject_string.Formatter()
    assert formatter.check_unused_args(set(), (), {}) is None


def test_formatter_check_unused_args_is_called():
    class TrackingFormatter(subject_string.Formatter):
        def __init__(self):
            self.checked = None

        def check_unused_args(self, used_args, args, kwargs):
            self.checked = (set(used_args), args, kwargs)

    formatter = TrackingFormatter()
    result = formatter.format("{0} {name}", "hello", name="world")

    assert result == "hello world"
    assert formatter.checked == (
        {0, "name"},
        ("hello",),
        {"name": "world"},
    )


def test_formatter_custom_format_field():
    class BracketFormatter(subject_string.Formatter):
        def format_field(self, value, format_spec):
            return f"[{format(value, format_spec)}]"

    formatter = BracketFormatter()
    assert formatter.format("{name}", name="Alice") == "[Alice]"


def test_formatter_custom_get_value():
    class DefaultFormatter(subject_string.Formatter):
        def get_value(self, key, args, kwargs):
            try:
                return super().get_value(key, args, kwargs)
            except KeyError:
                return "default"

    formatter = DefaultFormatter()
    assert formatter.format("{unknown}") == "default"


def test_formatter_custom_conversion():
    class CustomFormatter(subject_string.Formatter):
        def convert_field(self, value, conversion):
            if conversion == "u":
                return str(value).upper()
            return super().convert_field(value, conversion)

    formatter = CustomFormatter()
    assert formatter.format("{0!u}", "hello") == "HELLO"


def test_formatter_custom_parse():
    class CustomFormatter(subject_string.Formatter):
        def parse(self, format_string):
            yield format_string, None, None, None

    formatter = CustomFormatter()
    assert formatter.format("hello {name}") == "hello {name}"


def test_formatter_custom_get_field():
    class CustomFormatter(subject_string.Formatter):
        def get_field(self, field_name, args, kwargs):
            return "custom", field_name

    formatter = CustomFormatter()
    assert formatter.format("{anything}") == "custom"


def test_formatter_recursive_format_specification():
    formatter = subject_string.Formatter()
    assert formatter.format("{0:{1}.{2}f}", 3.14159, 8, 2) == "    3.14"


def test_formatter_formatting_preserves_unicode():
    formatter = subject_string.Formatter()
    assert formatter.format("こんにちは, {}!", "世界") == "こんにちは, 世界!"