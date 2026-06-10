"""Tests for src/file_utils.py."""


import pytest

from src.file_utils import (
    ensure_dir,
    file_size,
    list_files,
    read_csv,
    read_json,
    read_text,
    safe_delete,
    write_csv,
    write_json,
    write_text,
)

# --- read_text / write_text ---

class TestTextIO:
    def test_round_trip(self, tmp_path):
        p = tmp_path / "hello.txt"
        write_text(p, "hello world")
        assert read_text(p) == "hello world"

    def test_creates_parent_dirs(self, tmp_path):
        p = tmp_path / "a" / "b" / "c.txt"
        write_text(p, "nested")
        assert read_text(p) == "nested"

    def test_overwrite(self, tmp_path):
        p = tmp_path / "f.txt"
        write_text(p, "first")
        write_text(p, "second")
        assert read_text(p) == "second"

    def test_unicode(self, tmp_path):
        p = tmp_path / "uni.txt"
        write_text(p, "café ñ 日本語")
        assert read_text(p) == "café ñ 日本語"

    def test_read_nonexistent_raises(self, tmp_path):
        with pytest.raises(FileNotFoundError):
            read_text(tmp_path / "nope.txt")


# --- read_json / write_json ---

class TestJsonIO:
    def test_round_trip(self, tmp_path):
        p = tmp_path / "data.json"
        data = {"a": 1, "b": [2, 3]}
        write_json(p, data)
        assert read_json(p) == data

    def test_sort_keys(self, tmp_path):
        p = tmp_path / "sorted.json"
        write_json(p, {"b": 2, "a": 1}, sort_keys=True)
        raw = p.read_text()
        assert raw.index('"a"') < raw.index('"b"')

    def test_creates_parent_dirs(self, tmp_path):
        p = tmp_path / "sub" / "dir" / "file.json"
        write_json(p, [1, 2])
        assert read_json(p) == [1, 2]


# --- read_csv / write_csv ---

class TestCsvIO:
    def test_round_trip(self, tmp_path):
        p = tmp_path / "data.csv"
        rows = [{"name": "Alice", "age": "30"}, {"name": "Bob", "age": "25"}]
        write_csv(p, rows)
        result = read_csv(p)
        assert result == rows

    def test_custom_delimiter(self, tmp_path):
        p = tmp_path / "tab.csv"
        rows = [{"x": "1", "y": "2"}]
        write_csv(p, rows, delimiter="\t")
        result = read_csv(p, delimiter="\t")
        assert result == rows

    def test_empty_rows_noop(self, tmp_path):
        p = tmp_path / "empty.csv"
        write_csv(p, [])
        assert not p.exists()

    def test_explicit_fieldnames(self, tmp_path):
        p = tmp_path / "fields.csv"
        rows = [{"a": "1", "b": "2"}]
        write_csv(p, rows, fieldnames=["b", "a"])
        content = p.read_text()
        assert content.startswith("b,a")


# --- list_files ---

class TestListFiles:
    def test_glob(self, tmp_path):
        (tmp_path / "a.txt").touch()
        (tmp_path / "b.py").touch()
        result = list_files(tmp_path, "*.txt")
        assert len(result) == 1
        assert result[0].name == "a.txt"

    def test_recursive(self, tmp_path):
        sub = tmp_path / "sub"
        sub.mkdir()
        (tmp_path / "top.txt").touch()
        (sub / "deep.txt").touch()
        result = list_files(tmp_path, "*.txt", recursive=True)
        assert len(result) == 2

    def test_no_match(self, tmp_path):
        assert list_files(tmp_path, "*.xyz") == []


# --- ensure_dir ---

class TestEnsureDir:
    def test_creates_nested(self, tmp_path):
        p = tmp_path / "a" / "b" / "c"
        result = ensure_dir(p)
        assert result.is_dir()

    def test_idempotent(self, tmp_path):
        p = tmp_path / "d"
        ensure_dir(p)
        ensure_dir(p)
        assert p.is_dir()


# --- file_size ---

class TestFileSize:
    def test_basic(self, tmp_path):
        p = tmp_path / "sized.txt"
        p.write_text("hello")
        assert file_size(p) == 5

    def test_empty(self, tmp_path):
        p = tmp_path / "empty.txt"
        p.write_text("")
        assert file_size(p) == 0


# --- safe_delete ---

class TestSafeDelete:
    def test_deletes_existing(self, tmp_path):
        p = tmp_path / "to_delete.txt"
        p.write_text("bye")
        assert safe_delete(p) is True
        assert not p.exists()

    def test_nonexistent(self, tmp_path):
        assert safe_delete(tmp_path / "nope.txt") is False

    def test_directory_not_deleted(self, tmp_path):
        d = tmp_path / "adir"
        d.mkdir()
        assert safe_delete(d) is False
        assert d.is_dir()
