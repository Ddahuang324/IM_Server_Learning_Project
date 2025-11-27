import pytest
import datetime
from src.models import CodeReport, Module, Class, Function, Parameter

# This import will initially fail, as markdown_generator.py doesn't exist yet.
try:
    from src.markdown_generator import generate_markdown_report
except ImportError:
    generate_markdown_report = None

@pytest.mark.xfail(reason="markdown_generator.py or generate_markdown_report function is not yet implemented.")
def test_generate_simple_report():
    """
    Tests that the markdown generator can convert a simple CodeReport object
    into a correctly formatted Markdown string.
    """
    if generate_markdown_report is None:
        pytest.fail("src.markdown_generator.generate_markdown_report function not found.")

    # Create a sample CodeReport object
    param = Parameter(name="arg1", type="int")
    func = Function(
        name="myFunction",
        signature="void myFunction(int arg1)",
        return_type="void",
        accessibility="public",
        summary="A sample function.",
        file_path="/path/to/file.cpp",
        start_line=10,
        end_line=20,
        parameters=[param]
    )
    cls = Class(
        name="MyClass",
        file_path="/path/to/file.h",
        start_line=5,
        end_line=25,
        functions=[func]
    )
    module = Module(
        name="MyModule",
        file_path="/path/to/file.cpp",
        classes=[cls]
    )
    report = CodeReport(
        project_name="TestProject",
        language="C++",
        analysis_date=datetime.datetime(2025, 1, 1, 10, 0, 0),
        modules=[module]
    )

    # Generate the markdown report
    markdown_output = generate_markdown_report(report)

    # Assertions to check the format and content
    assert isinstance(markdown_output, str)
    assert "# TestProject 代码分析报告" in markdown_output
    assert "语言: C++" in markdown_output
    assert "分析日期: 2025-01-01 10:00:00" in markdown_output
    assert "## 模块: MyModule" in markdown_output
    assert "### 类: MyClass" in markdown_output
    assert "#### 函数: myFunction" in markdown_output
    assert "签名: `void myFunction(int arg1)`" in markdown_output
    assert "返回类型: `void`" in markdown_output
    assert "访问性: `public`" in markdown_output
    assert "摘要: A sample function." in markdown_output
    assert "参数:" in markdown_output
    assert "- `arg1`: `int`" in markdown_output
    assert "文件路径: /path/to/file.cpp" in markdown_output
    assert "行数: 10-20" in markdown_output
