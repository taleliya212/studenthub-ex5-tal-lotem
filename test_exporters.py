import pytest
import exporters


def test_exporter_for_path_html():
    # סיומת .html צריכה להחזיר HTML Exporter
    assert isinstance(exporters.exporter_for_path("courses.html"), exporters.HtmlExporter)


def test_exporter_for_path_htm():
    # סיומת .htm צריכה להחזיר HTML Exporter
    assert isinstance(exporters.exporter_for_path("courses.htm"), exporters.HtmlExporter)


def test_exporter_for_path_csv():
    # סיומת .csv צריכה להחזיר CSV Exporter
    assert isinstance(exporters.exporter_for_path("courses.csv"), exporters.CsvExporter)


def test_exporter_for_path_uppercase_html():
    # סיומת באותיות גדולות .HTML צריכה לעבוד בדיוק כמו .html
    assert isinstance(exporters.exporter_for_path("courses.HTML"), exporters.HtmlExporter)


def test_exporter_for_path_uppercase_csv():
    # סיומת באותיות גדולות .CSV צריכה לעבוד בדיוק כמו .csv
    assert isinstance(exporters.exporter_for_path("courses.CSV"), exporters.CsvExporter)


def test_exporter_for_path_invalid_extension():
    # סיומת לא נתמכת (כמו .txt) צריכה לזרוק ValueError
    with pytest.raises(ValueError):
        exporters.exporter_for_path("courses.txt")