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


def test_string_constants_have_expected_lengths():
    assert len(subject_string.whitespace) == 6
    assert len(subject_string.ascii_lowercase) == 26
    assert len(subject_string.ascii_uppercase) == 26
    assert len(subject_string.ascii_letters) == 52
    assert len(subject_string.digits) == 10
    assert len(subject_string.hexdigits) == 22
    assert len(subject_string.octdigits) == 8
    assert len(subject_string.punctuation) == 32
    assert len(subject_string.printable) == 100


def test_string_constants_contain_no_duplicates():
    for name in (
        "whitespace",
        "ascii_lowercase",
        "ascii_uppercase",
        "ascii_letters",
        "digits",
        "hexdigits",
        "octdigits",
        "punctuation",
        "printable",
    ):
        value = getattr(subject_string, name)
        assert len(value) == len(set(value))


def test_all_is_expected():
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
        ("", ""),
        ("   ", ""),
        ("one\ttwo\nthree", "One Two Three"),
        ("multiple\r\nwhitespace", "Multiple Whitespace"),
        ("123 ABC", "123 Abc"),
        ("éCOLE", "École"),
        ("already Capitalized", "Already Capitalized"),
    ],
)
def test_capwords_default_separator(value, expected):
    assert subject_string.capwords(value) == expected


@pytest.mark.parametrize(
    ("value", "separator", "expected"),
    [
        ("one,two,three", ",", "One,Two,Three"),
        ("one,,two", ",", "One,,Two"),
        (",one,two,", ",", ",One,Two,"),
        ("one two three", " ", "One Two Three"),
        ("one::two::three", "::", "One::Two::Three"),
        ("", ",", ""),
        ("hello", ",", "Hello"),
        ("a.b.c", ".", "A.B.C"),
    ],
)
def test_capwords_custom_separator(value, separator, expected):
    assert subject_string.capwords(value, separator) == expected


def test_capwords_with_none_separator():
    assert subject_string.capwords("  one\t two\nthree  ", None) == (
        "One Two Three"
    )


def test_capwords_with_empty_separator():
    assert subject_string.capwords("one two  three", "") == "One Two Three"


def test_capwords_requires_string_input():
    with pytest.raises(AttributeError):
        subject_string.capwords(None)

    with pytest.raises(AttributeError):
        subject_string.capwords(123)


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
    template = subject_string.Template("Price: $$100")
    assert template.substitute() == "Price: $100"


def test_template_escaped_delimiter_with_substitution():
    template = subject_string.Template("$$$name")
    assert template.substitute(name="value") == "$value"


def test_template_substitution_converts_values_to_strings():
    template = subject_string.Template("$number $flag")
    assert template.substitute(number=42, flag=True) == "42 True"


def test_template_mapping_argument():
    template = subject_string.Template("$name is $age")
    assert template.substitute({"name": "Alice", "age": 20}) == (
        "Alice is 20"
    )


def test_template_mapping_and_keyword_arguments():
    template = subject_string.Template("$name $city")
    assert template.substitute({"name": "Alice", "city": "Paris"}, name="Bob") == (
        "Bob Paris"
    )


def test_template_keyword_arguments_override_mapping():
    template = subject_string.Template("$value")
    assert template.substitute({"value": "mapping"}, value="keyword") == (
        "keyword"
    )


def test_template_case_insensitive_identifier_matching():
    template = subject_string.Template("$name ${NAME}")
    assert template.substitute(name="Alice", NAME="Bob") == "Alice Bob"


def test_template_identifier_rules():
    template = subject_string.Template("$_name $name2 ${_private}")
    assert template.substitute(
        _name="A",
        name2="B",
        _private="C",
    ) == "A B C"


def test_template_substitute_missing_identifier_raises_keyerror():
    template = subject_string.Template("Hello, $name!")
    with pytest.raises(KeyError, match="name"):
        template.substitute()


@pytest.mark.parametrize(
    "value",
    [
        "$",
        "$-",
        "$9name",
        "${}",
        "${name",
        "${name!}",
        "$ name",
    ],
)
def test_template_substitute_invalid_placeholders(value):
    template = subject_string.Template(value)
    with pytest.raises(ValueError, match="Invalid placeholder"):
        template.substitute()


def test_template_invalid_placeholder_reports_line_and_column():
    template = subject_string.Template("first line\nsecond $-")
    with pytest.raises(
        ValueError,
        match=r"Invalid placeholder in string: line 2, col 8",
    ):
        template.substitute()


def test_template_invalid_placeholder_on_first_line():
    template = subject_string.Template("abc $-")
    with pytest.raises(
        ValueError,
        match=r"Invalid placeholder in string: line 1, col 5",
    ):
        template.substitute()


def test_template_safe_substitute_preserves_missing_identifier():
    template = subject_string.Template("Hello, $name!")
    assert template.safe_substitute() == "Hello, $name!"


def test_template_safe_substitute_replaces_available_identifiers():
    template = subject_string.Template("$first $missing $second")
    assert template.safe_substitute(first="A", second="B") == (
        "A $missing B"
    )


def test_template_safe_substitute_preserves_invalid_placeholders():
    template = subject_string.Template("value $- and ${")
    assert template.safe_substitute() == "value $- and ${"


def test_template_safe_substitute_escapes_delimiters():
    template = subject_string.Template("$$ and $$$name")
    assert template.safe_substitute(name="Alice") == "$ and $Alice"


def test_template_is_valid_for_normal_templates():
    assert subject_string.Template("Hello, $name").is_valid()
    assert subject_string.Template("${name} and $age").is_valid()
    assert subject_string.Template("No placeholders").is_valid()
    assert subject_string.Template("$$").is_valid()


@pytest.mark.parametrize(
    "value",
    [
        "$",
        "$-",
        "$9name",
        "${}",
        "${name",
        "${name!}",
    ],
)
def test_template_is_invalid_for_malformed_placeholders(value):
    assert subject_string.Template(value).is_valid() is False


def test_template_get_identifiers():
    template = subject_string.Template("$name ${age} $city")
    assert template.get_identifiers() == ["name", "age", "city"]


def test_template_get_identifiers_preserves_first_occurrence_order():
    template = subject_string.Template("$name $age $name ${age} $city")
    assert template.get_identifiers() == ["name", "age", "city"]


def test_template_get_identifiers_ignores_escaped_delimiters():
    template = subject_string.Template("$$ $name $$$age")
    assert template.get_identifiers() == ["name", "age"]


def test_template_get_identifiers_empty_for_no_placeholders():
    assert subject_string.Template("plain text").get_identifiers() == []


def test_template_get_identifiers_with_invalid_placeholder():
    template = subject_string.Template("$name $-")
    assert template.get_identifiers() == ["name"]


def test_template_custom_delimiter():
    class PercentTemplate(subject_string.Template):
        delimiter = "%"

    template = PercentTemplate("Hello, %name %%")
    assert template.substitute(name="World") == "Hello, World %"


def test_template_custom_identifier_pattern():
    class CustomTemplate(subject_string.Template):
        idpattern = r"[a-z]+"

    template = CustomTemplate("$name $other")
    assert template.substitute(name="A", other="B") == "A B"


def test_template_custom_braced_identifier_pattern():
    class CustomTemplate(subject_string.Template):
        braceidpattern = r"[0-9]+"

    template = CustomTemplate("$name ${123}")
    assert template.substitute(name="A", **{"123": "B"}) == "A B"


def test_template_custom_pattern():
    class CustomTemplate(subject_string.Template):
        pattern = r"""
            \$(?:
                (?P<escaped>\$) |
                (?P<named>[a-z]+) |
                (?P<braced>\{[a-z]+\}) |
                (?P<invalid>)
            )
        """

    template = CustomTemplate("$name $$")
    assert template.substitute(name="Alice") == "Alice $"


def test_template_stores_original_template():
    value = "Hello, $name"
    template = subject_string.Template(value)
    assert template.template == value


def test_formatter_basic_positional_formatting():
    formatter = subject_string.Formatter()
    assert formatter.format("Hello, {}!", "World") == "Hello, World!"


def test_formatter_named_formatting():
    formatter = subject_string.Formatter()
    assert formatter.format("Hello, {name}!", name="World") == "Hello, World!"


def test_formatter_manual_positional_formatting():
    formatter = subject_string.Formatter()
    assert formatter.format("{1} {0}", "first", "second") == (
        "second first"
    )


def test_formatter_automatic_positional_numbering():
    formatter = subject_string.Formatter()
    assert formatter.format("{} {} {}", "a", "b", "c") == "a b c"


def test_formatter_mixed_literal_and_fields():
    formatter = subject_string.Formatter()
    assert formatter.format("A{0}B{name}C", "X", name="Y") == "AXBYC"


def test_formatter_format_specification():
    formatter = subject_string.Formatter()
    assert formatter.format("{:.2f}", 3.14159) == "3.14"
    assert formatter.format("{:04d}", 7) == "0007"


def test_formatter_conversion_flags():
    formatter = subject_string.Formatter()
    assert formatter.format("{!s}", "hello") == "hello"
    assert formatter.format("{!r}", "hello") == "'hello'"
    assert formatter.format("{!a}", "café") == "'caf\\xe9'"


def test_formatter_nested_format_specification():
    formatter = subject_string.Formatter()
    assert formatter.format("{0:{1}}", 12, "04d") == "0012"


def test_formatter_attribute_access():
    class Person:
        name = "Alice"

    formatter = subject_string.Formatter()
    assert formatter.format("{0.name}", Person()) == "Alice"


def test_formatter_item_access():
    formatter = subject_string.Formatter()
    assert formatter.format("{0[1]}", ["a", "b", "c"]) == "b"
    assert formatter.format("{data[key]}", data={"key": "value"}) == "value"


def test_formatter_mixed_attribute_and_item_access():
    class Item:
        def __init__(self):
            self.values = {"name": "Alice"}

    formatter = subject_string.Formatter()
    assert formatter.format("{0.values[name]}", Item()) == "Alice"


def test_formatter_vformat():
    formatter = subject_string.Formatter()
    assert formatter.vformat(
        "{0} {name}",
        ("hello",),
        {"name": "world"},
    ) == "hello world"


def test_formatter_parse():
    formatter = subject_string.Formatter()
    parsed = list(formatter.parse("Hello {name}!"))
    assert parsed == [
        ("Hello ", "name", "", None),
        ("!", None, None, None),
    ]


def test_formatter_get_value():
    formatter = subject_string.Formatter()
    assert formatter.get_value(0, ("hello",), {}) == "hello"
    assert formatter.get_value("name", (), {"name": "Alice"}) == "Alice"


def test_formatter_get_field():
    formatter = subject_string.Formatter()
    value, first = formatter.get_field("0", ("hello",), {})
    assert value == "hello"
    assert first == 0


def test_formatter_convert_field():
    formatter = subject_string.Formatter()
    assert formatter.convert_field(123, None) == 123
    assert formatter.convert_field(123, "s") == "123"
    assert formatter.convert_field("hello", "r") == "'hello'"
    assert formatter.convert_field("café", "a") == "'caf\\xe9'"


def test_formatter_unknown_conversion_raises_valueerror():
    formatter = subject_string.Formatter()
    with pytest.raises(ValueError, match="Unknown conversion specifier"):
        formatter.format("{!x}", "value")


def test_formatter_missing_positional_argument_raises_indexerror():
    formatter = subject_string.Formatter()
    with pytest.raises(IndexError):
        formatter.format("{}")


def test_formatter_missing_keyword_argument_raises_keyerror():
    formatter = subject_string.Formatter()
    with pytest.raises(KeyError):
        formatter.format("{missing}")


def test_formatter_missing_attribute_raises_attributeerror():
    formatter = subject_string.Formatter()
    with pytest.raises(AttributeError):
        formatter.format("{0.missing}", object())


def test_formatter_missing_item_raises_keyerror():
    formatter = subject_string.Formatter()
    with pytest.raises(KeyError):
        formatter.format("{0[missing]}", {})


def test_formatter_invalid_format_specification_raises_valueerror():
    formatter = subject_string.Formatter()
    with pytest.raises(ValueError):
        formatter.format("{0:invalid}", 10)


def test_formatter_mixing_automatic_and_manual_numbering_raises_valueerror():
    formatter = subject_string.Formatter()
    with pytest.raises(ValueError, match="cannot switch"):
        formatter.format("{} {0}", "value")

    with pytest.raises(ValueError, match="cannot switch"):
        formatter.format("{0} {}", "value")


def test_formatter_escaped_braces():
    formatter = subject_string.Formatter()
    assert formatter.format("{{hello}}") == "{hello}"


def test_formatter_literal_string_without_fields():
    formatter = subject_string.Formatter()
    assert formatter.format("plain text") == "plain text"


def test_formatter_empty_format_string():
    formatter = subject_string.Formatter()
    assert formatter.format("") == ""


def test_formatter_check_unused_args_is_noop():
    formatter = subject_string.Formatter()
    assert formatter.check_unused_args(set(), (), {}) is None


def test_formatter_format_field_uses_builtin_formatting():
    formatter = subject_string.Formatter()
    assert formatter.format_field(42, "05d") == "00042"
    assert formatter.format_field("hello", ">10") == "     hello"


def test_formatter_recursion_depth_boundary():
    formatter = subject_string.Formatter()
    with pytest.raises(ValueError, match="Max string recursion exceeded"):
        formatter._vformat("", (), {}, set(), -1)


def test_formatter_custom_format_field():
    class CustomFormatter(subject_string.Formatter):
        def format_field(self, value, format_spec):
            if format_spec == "upper":
                return str(value).upper()
            return super().format_field(value, format_spec)

    formatter = CustomFormatter()
    assert formatter.format("{:upper}", "hello") == "HELLO"


def test_formatter_custom_get_value():
    class CustomFormatter(subject_string.Formatter):
        def get_value(self, key, args, kwargs):
            if key == "special":
                return "custom"
            return super().get_value(key, args, kwargs)

    formatter = CustomFormatter()
    assert formatter.format("{special}") == "custom"


def test_formatter_custom_check_unused_args():
    class StrictFormatter(subject_string.Formatter):
        def check_unused_args(self, used_args, args, kwargs):
            unused = set(kwargs) - used_args
            if unused:
                raise ValueError("Unused arguments")

    formatter = StrictFormatter()
    assert formatter.format("{used}", used="yes") == "yes"

    with pytest.raises(ValueError, match="Unused arguments"):
        formatter.format("{used}", used="yes", unused="no")