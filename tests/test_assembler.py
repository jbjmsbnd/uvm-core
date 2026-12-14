"""Тесты ассемблера этапа 1."""

import pytest
from src.assembler import (
    build_ir,
    format_ir,
    parse_command,
    read_csv,
)


def write_csv(tmp_path, text):
    """Записать CSV во временный файл и вернуть путь."""
    path = tmp_path / "prog.csv"
    path.write_text(text, encoding="utf-8")
    return path


def test_read_csv_header(tmp_path):
    """CSV с правильным заголовком читается."""
    path = write_csv(tmp_path, "op,a,b,c,d,e\nLOAD,21,127,738,,\n")
    rows = read_csv(path)
    assert rows[0]["op"] == "LOAD"


def test_parse_lowercase_op():
    """Мнемоника в нижнем регистре нормализуется."""
    cmd = parse_command({"op": "load", "a": "21", "b": "127",
                         "c": "738", "d": "", "e": ""})
    assert cmd.op == "LOAD"
    assert cmd.fields == {"a": 21, "b": 127, "c": 738}


def test_unknown_op():
    """Неизвестная мнемоника вызывает ошибку."""
    with pytest.raises(ValueError):
        parse_command({"op": "NOPE", "a": "1", "b": "2",
                       "c": "", "d": "", "e": ""})


def test_four_spec_tests():
    """Все 4 команды из спецификации разбираются."""
    rows = [
        {"op": "LOAD", "a": "21", "b": "127", "c": "738",
         "d": "", "e": ""},
        {"op": "READ", "a": "2", "b": "95", "c": "66",
         "d": "549", "e": ""},
        {"op": "WRITE", "a": "16", "b": "8", "c": "102",
         "d": "134", "e": ""},
        {"op": "SHL", "a": "24", "b": "25", "c": "34",
         "d": "89", "e": "241"},
    ]
    ir = build_ir(rows)
    assert [c.op for c in ir] == ["LOAD", "READ", "WRITE", "SHL"]
    assert ir[0].fields == {"a": 21, "b": 127, "c": 738}
    assert ir[3].fields == {"a": 24, "b": 25, "c": 34,
                            "d": 89, "e": 241}


def test_format_ir():
    """Формат IR соответствует ожидаемому."""
    ir = build_ir([
        {"op": "LOAD", "a": "21", "b": "127", "c": "738",
         "d": "", "e": ""},
    ])
    assert format_ir(ir) == "op=LOAD, a=21, b=127, c=738"
