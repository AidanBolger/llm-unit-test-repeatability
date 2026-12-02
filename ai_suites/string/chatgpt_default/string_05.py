import pytest
import subject_string


def test_public_constants():
    assert subject_string.whitespace == ' \t\n\r\v\f'
    assert subject_string.ascii_lowercase == 'abcdefghijklmnopqrstuvwxyz'
    assert subject_string.ascii_uppercase == 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'
    assert subject_string.ascii_letters == (
        'abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ'
    )
    assert subject_string.digits == '0123456789'
    assert subject_string.hexdigits == '0123456789abcdefABCDEF'
    assert subject_string.octdigits == '01234567'
    assert subject_string.punctuation == r"""!"#$%&'()*+,-./:;<=>?@[\]^_`{|}~"""
    assert subject_string.printable == (
        subject_string.digits
        + subject_string.ascii_letters
        + subject_string.punctuation
        + subject_string.whitespace
    )


def test_public_constants_have_expected_lengths():
    assert len(subject_string.whitespace) == 6
    assert len(subject_string.ascii_lowercase) == 26
    assert len(subject_string.ascii_uppercase) == 26
    assert len(subject_string.ascii_letters) == 52
    assert len(subject_string.digits) == 10
    assert len(subject_string.hexdigits) == 22
    assert len(subject_string.octdigits) == 8
    assert len(subject_string.punctuation) == 32
    assert len(subject_string.printable) == 100


def test_public_constants_contain_expected_characters():
    assert set(subject_string.ascii_lowercase) == set(
        'abcdefghijklmnopqrstuvwxyz'
    )
    assert set(subject_string.ascii_uppercase) == set(
        'ABCDEFGHIJKLMNOPQRSTUVWXYZ'
    )
    assert set(subject_string.digits) == set('0123456789')
    assert set(subject_string.octdigits) <= set(subject_string.digits)
    assert set(subject_string.hexdigits) == set(
        '0123456789abcdefABCDEF'
    )
    assert set(subject_string.punctuation).isdisjoint(
        set(subject_string.ascii_letters + subject_string.digits)
    )


def test_all_exports_are_available():
    expected = {
        'ascii_letters',
        'ascii_lowercase',
        'ascii_uppercase',
        'capwords',
        'digits',
        'hexdigits',
        'octdigits',
        'printable',
        'punctuation',
        'whitespace',
        'Formatter',
        'Template',
    }
    assert set(subject_string.__all__) == expected
    for name in expected:
        assert hasattr(subject_string, name)


@pytest.mark.parametrize(
    ('source', 'expected'),
    [
        ('hello world', 'Hello World'),
        (' aBc  dEf ', 'Abc Def'),
        ('HELLO WORLD', 'Hello World'),
        ('', ''),
        ('   ', ''),
        ('one', 'One'),
        ('one\ttwo\nthree', 'One Two Three'),
        ('hello-world', 'Hello-world'),
        ('123 abc', '123 Abc'),
        ('éCOLE', 'École'),
    ],
)
def test_capwords_default_separator(source, expected):
    assert subject_string.capwords(source) == expected


@pytest.mark.parametrize(
    ('source', 'separator', 'expected'),
    [
        ('one,two,three', ',', 'One,Two,Three'),
        ('a::b::c', '::', 'A::B::C'),
        (' one  two ', ' ', ' One  Two '),
        ('one,two,,three', ',', 'One,Two,,Three'),
        ('', ',', ''),
        ('one', ',', 'One'),
        ('a,b,c', '|', 'A,B,C'),
    ],
)
def test_capwords_custom_separator(source, separator, expected):
    assert subject_string.capwords(source, separator) == expected


def test_capwords_none_separator_matches_default():
    assert subject_string.capwords(' aBc  dEf ', None) == 'Abc Def'


def test_capwords_empty_separator_uses_default_behavior():
    assert subject_string.capwords(' aBc  dEf ', '') == 'Abc Def'


def test_capwords_non_string_input_raises_attribute_error():
    with pytest.raises(AttributeError):
        subject_string.capwords(123)


def test_template_basic_named_substitution():
    template = subject_string.Template('Hello, $name!')
    assert template.substitute(name='World') == 'Hello, World!'


def test_template_braced_substitution():
    template = subject_string.Template('Hello, ${name}!')
    assert template.substitute({'name': 'World'}) == 'Hello, World!'


def test_template_multiple_substitutions():
    template = subject_string.Template('$first and ${second}')
    assert template.substitute(first='one', second='two') == 'one and two'


def test_template_escaped_delimiter():
    template = subject_string.Template('Cost: $$5')
    assert template.substitute() == 'Cost: $5'


def test_template_repeated_identifiers():
    template = subject_string.Template('$name, $name, ${name}')
    assert template.substitute(name='Alice') == 'Alice, Alice, Alice'


def test_template_substitution_converts_values_to_strings():
    template = subject_string.Template('$number $boolean')
    assert template.substitute(number=42, boolean=True) == '42 True'


def test_template_mapping_argument():
    template = subject_string.Template('$name')
    assert template.substitute({'name': 'Alice'}) == 'Alice'


def test_template_keyword_arguments_override_mapping():
    template = subject_string.Template('$name $other')
    assert template.substitute(
        {'name': 'Original', 'other': 'Value'},
        name='Override',
    ) == 'Override Value'


def test_template_empty_template():
    assert subject_string.Template('').substitute() == ''


def test_template_without_placeholders():
    assert subject_string.Template('plain text').substitute() == 'plain text'


def test_template_missing_key_raises_key_error():
    template = subject_string.Template('Hello, $name!')
    with pytest.raises(KeyError, match='name'):
        template.substitute()


def test_template_missing_braced_key_raises_key_error():
    template = subject_string.Template('${missing}')
    with pytest.raises(KeyError, match='missing'):
        template.substitute({})


@pytest.mark.parametrize(
    'source',
    [
        '$',
        '$!',
        '${}',
        '${name',
        '$9name',
        '$-name',
        '$ name',
    ],
)
def test_template_invalid_placeholders_raise_value_error(source):
    template = subject_string.Template(source)
    with pytest.raises(ValueError, match='Invalid placeholder'):
        template.substitute()


def test_template_invalid_placeholder_reports_line_and_column():
    template = subject_string.Template('first line\nsecond $')
    with pytest.raises(
        ValueError,
        match=r'line 2, col 8',
    ):
        template.substitute()


def test_template_invalid_placeholder_on_first_line_reports_position():
    template = subject_string.Template('abc $')
    with pytest.raises(ValueError, match=r'line 1, col 5'):
        template.substitute()


def test_template_safe_substitute_missing_key_preserves_placeholder():
    template = subject_string.Template('Hello, $name!')
    assert template.safe_substitute() == 'Hello, $name!'


def test_template_safe_substitute_preserves_braced_missing_key():
    template = subject_string.Template('${missing}')
    assert template.safe_substitute({}) == '${missing}'


def test_template_safe_substitute_replaces_available_keys():
    template = subject_string.Template('$first ${second} $missing')
    assert template.safe_substitute(
        first='one',
        second='two',
    ) == 'one two $missing'


def test_template_safe_substitute_handles_escaped_delimiter():
    template = subject_string.Template('$$ and $name')
    assert template.safe_substitute(name='value') == '$ and value'


@pytest.mark.parametrize(
    'source',
    [
        '$',
        '$!',
        '${}',
        '${name',
        '$9name',
        '$-name',
    ],
)
def test_template_safe_substitute_preserves_invalid_placeholders(source):
    template = subject_string.Template(source)
    assert template.safe_substitute() == source


def test_template_is_valid_for_plain_text():
    assert subject_string.Template('plain text').is_valid() is True


def test_template_is_valid_for_named_placeholders():
    assert subject_string.Template('$name ${other}').is_valid() is True


def test_template_is_valid_for_escaped_delimiters():
    assert subject_string.Template('$$').is_valid() is True


def test_template_is_invalid_for_malformed_placeholders():
    assert subject_string.Template('hello $').is_valid() is False
    assert subject_string.Template('${}').is_valid() is False
    assert subject_string.Template('$9name').is_valid() is False


def test_template_get_identifiers_returns_unique_names_in_order():
    template = subject_string.Template(
        '$first ${second} $first ${third} $second'
    )
    assert template.get_identifiers() == ['first', 'second', 'third']


def test_template_get_identifiers_returns_empty_list_without_placeholders():
    assert subject_string.Template('plain text').get_identifiers() == []


def test_template_get_identifiers_ignores_escaped_delimiters():
    assert subject_string.Template('$$ and $name').get_identifiers() == [
        'name'
    ]


def test_template_get_identifiers_with_invalid_placeholder():
    assert subject_string.Template('hello $').get_identifiers() == []


def test_template_identifiers_are_case_insensitive_for_matching():
    template = subject_string.Template('$NAME')
    assert template.substitute(name='Alice') == 'Alice'


def test_template_preserves_identifier_spelling():
    template = subject_string.Template('$Name $name')
    assert template.get_identifiers() == ['Name', 'name']


def test_template_identifier_may_start_with_underscore():
    template = subject_string.Template('$_name and ${_other2}')
    assert template.get_identifiers() == ['_name', '_other2']
    assert template.substitute(_name='one', _other2='two') == 'one and two'


def test_template_identifier_allows_digits_after_first_character():
    template = subject_string.Template('$item123')
    assert template.substitute(item123='value') == 'value'


def test_template_identifier_does_not_allow_digit_as_first_character():
    template = subject_string.Template('$123')
    assert template.is_valid() is False


def test_template_non_ascii_identifier_is_invalid():
    template = subject_string.Template('$éname')
    assert template.is_valid() is False


def test_template_custom_delimiter():
    class PercentTemplate(subject_string.Template):
        delimiter = '%'

    template = PercentTemplate('%name %%')
    assert template.substitute(name='Alice') == 'Alice %'


def test_template_custom_identifier_pattern():
    class NumericTemplate(subject_string.Template):
        idpattern = r'[a-z]+'

    template = NumericTemplate('$name')
    assert template.substitute(name='value') == 'value'


def test_template_custom_braced_identifier_pattern():
    class CustomTemplate(subject_string.Template):
        idpattern = r'[a-z]+'
        braceidpattern = r'[0-9]+'

    template = CustomTemplate('$name ${123}')
    assert template.get_identifiers() == ['name', '123']
    assert template.substitute(name='Alice', **{'123': 'number'}) == (
        'Alice number'
    )


def test_formatter_basic_positional_formatting():
    formatter = subject_string.Formatter()
    assert formatter.format('Hello, {}!', 'World') == 'Hello, World!'


def test_formatter_named_formatting():
    formatter = subject_string.Formatter()
    assert formatter.format('Hello, {name}!', name='World') == 'Hello, World!'


def test_formatter_manual_positional_indexing():
    formatter = subject_string.Formatter()
    assert formatter.format('{1} {0}', 'first', 'second') == 'second first'


def test_formatter_automatic_positional_indexing():
    formatter = subject_string.Formatter()
    assert formatter.format('{} {} {}', 'a', 'b', 'c') == 'a b c'


def test_formatter_literal_text_without_fields():
    formatter = subject_string.Formatter()
    assert formatter.format('plain text') == 'plain text'


def test_formatter_empty_format_string():
    formatter = subject_string.Formatter()
    assert formatter.format('') == ''


def test_formatter_format_specification():
    formatter = subject_string.Formatter()
    assert formatter.format('{:05d}', 42) == '00042'
    assert formatter.format('{:.2f}', 3.14159) == '3.14'


def test_formatter_conversion_string():
    formatter = subject_string.Formatter()
    assert formatter.format('{!s}', 123) == '123'


def test_formatter_conversion_repr():
    formatter = subject_string.Formatter()
    assert formatter.format('{!r}', 'hello') == "'hello'"


def test_formatter_conversion_ascii():
    formatter = subject_string.Formatter()
    assert formatter.format('{!a}', 'café') == "'caf\\xe9'"


def test_formatter_unknown_conversion_raises_value_error():
    formatter = subject_string.Formatter()
    with pytest.raises(ValueError, match='Unknown conversion specifier'):
        formatter.format('{!q}', 'value')


def test_formatter_attribute_lookup():
    formatter = subject_string.Formatter()

    class Person:
        name = 'Alice'

    assert formatter.format('{0.name}', Person()) == 'Alice'


def test_formatter_item_lookup():
    formatter = subject_string.Formatter()
    assert formatter.format('{0[1]}', ['first', 'second']) == 'second'


def test_formatter_nested_attribute_and_item_lookup():
    formatter = subject_string.Formatter()

    class Person:
        def __init__(self):
            self.details = {'city': 'Guelph'}

    assert formatter.format('{0.details[city]}', Person()) == 'Guelph'


def test_formatter_missing_positional_argument_raises_index_error():
    formatter = subject_string.Formatter()
    with pytest.raises(IndexError):
        formatter.format('{}')


def test_formatter_missing_keyword_argument_raises_key_error():
    formatter = subject_string.Formatter()
    with pytest.raises(KeyError):
        formatter.format('{missing}')


def test_formatter_missing_attribute_raises_attribute_error():
    formatter = subject_string.Formatter()

    class Person:
        pass

    with pytest.raises(AttributeError):
        formatter.format('{0.name}', Person())


def test_formatter_missing_item_raises_key_error():
    formatter = subject_string.Formatter()
    with pytest.raises(KeyError):
        formatter.format('{0[missing]}', {})


def test_formatter_cannot_mix_automatic_and_manual_numbering():
    formatter = subject_string.Formatter()
    with pytest.raises(ValueError, match='cannot switch'):
        formatter.format('{} {0}', 'value')


def test_formatter_cannot_mix_manual_and_automatic_numbering():
    formatter = subject_string.Formatter()
    with pytest.raises(ValueError, match='cannot switch'):
        formatter.format('{0} {}', 'value')


def test_formatter_vformat_matches_format():
    formatter = subject_string.Formatter()
    assert formatter.vformat(
        '{} {name}',
        ('hello',),
        {'name': 'world'},
    ) == 'hello world'


def test_formatter_parse_returns_expected_fields():
    formatter = subject_string.Formatter()
    parsed = list(formatter.parse('Hello {name}!'))
    assert parsed == [
        ('Hello ', 'name', '', None),
        ('!', None, None, None),
    ]


def test_formatter_get_value_with_integer_key():
    formatter = subject_string.Formatter()
    assert formatter.get_value(0, ('value',), {}) == 'value'


def test_formatter_get_value_with_string_key():
    formatter = subject_string.Formatter()
    assert formatter.get_value('name', (), {'name': 'Alice'}) == 'Alice'


def test_formatter_get_value_missing_integer_key_raises_index_error():
    formatter = subject_string.Formatter()
    with pytest.raises(IndexError):
        formatter.get_value(1, ('value',), {})


def test_formatter_get_value_missing_string_key_raises_key_error():
    formatter = subject_string.Formatter()
    with pytest.raises(KeyError):
        formatter.get_value('missing', (), {})


def test_formatter_convert_field_without_conversion():
    formatter = subject_string.Formatter()
    value = object()
    assert formatter.convert_field(value, None) is value


def test_formatter_convert_field_string_conversion():
    formatter = subject_string.Formatter()
    assert formatter.convert_field(123, 's') == '123'


def test_formatter_convert_field_repr_conversion():
    formatter = subject_string.Formatter()
    assert formatter.convert_field('hello', 'r') == "'hello'"


def test_formatter_convert_field_ascii_conversion():
    formatter = subject_string.Formatter()
    assert formatter.convert_field('é', 'a') == "'\\xe9'"


def test_formatter_convert_field_unknown_conversion():
    formatter = subject_string.Formatter()
    with pytest.raises(ValueError, match='Unknown conversion specifier'):
        formatter.convert_field('value', 'x')


def test_formatter_format_field_uses_builtin_formatting_behavior():
    formatter = subject_string.Formatter()
    assert formatter.format_field(42, '04d') == '0042'
    assert formatter.format_field('hello', '>8') == '   hello'


def test_formatter_get_field_positional_argument():
    formatter = subject_string.Formatter()
    value, used = formatter.get_field('0', ('hello',), {})
    assert value == 'hello'
    assert used == 0


def test_formatter_get_field_keyword_argument():
    formatter = subject_string.Formatter()
    value, used = formatter.get_field('name', (), {'name': 'Alice'})
    assert value == 'Alice'
    assert used == 'name'


def test_formatter_check_unused_args_is_noop():
    formatter = subject_string.Formatter()
    assert formatter.check_unused_args(set(), (), {}) is None


def test_formatter_vformat_allows_unused_arguments():
    formatter = subject_string.Formatter()
    assert formatter.vformat(
        '{0}',
        ('used', 'unused'),
        {'extra': 'unused'},
    ) == 'used'


def test_formatter_recursive_format_specification():
    formatter = subject_string.Formatter()
    assert formatter.format('{value:{width}}', value=7, width=3) == '  7'


def test_formatter_escaped_braces():
    formatter = subject_string.Formatter()
    assert formatter.format('{{value}}') == '{value}'


def test_formatter_invalid_format_string_raises_value_error():
    formatter = subject_string.Formatter()
    with pytest.raises(ValueError):
        formatter.format('{')