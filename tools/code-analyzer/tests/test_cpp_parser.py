import pytest
import os
from src.models import CodeReport, Class

# At the beginning, this import will fail, which is expected in TDD.
# We will create a placeholder for it to make the test runnable.
try:
    from src.cpp_parser import parse_cpp_file
except ImportError:
    parse_cpp_file = None

# The path to the C++ header file to be parsed.
# This path is relative to the project root.
USER_MANAGER_H_PATH = "EdoyumIMServer登录完成版本/EdoyumIMServer/UserManager.h"

def test_parse_user_manager_header():
    """
    Tests that the C++ parser can correctly identify the UserManager class
    from its header file.
    """
    # Ensure the function exists before calling it
    if parse_cpp_file is None:
        pytest.fail("src.cpp_parser.parse_cpp_file function not found.")

    # Get the absolute path of the file
    # The test assumes it runs from the root of the '易栈' project.
    abs_path = os.path.abspath(USER_MANAGER_H_PATH)
    
    # Check if the file exists to ensure the test environment is correct.
    assert os.path.exists(abs_path), f"Test file not found at: {abs_path}"

    # Call the parser function (which does not exist yet).
    report: CodeReport = parse_cpp_file(abs_path)

    # Assertions to verify the parsing result.
    assert report is not None
    assert len(report.modules) >= 1, "Expected at least one module to be parsed."
    
    # Find the class in all modules
    found_class = None
    for module in report.modules:
        for parsed_class in module.classes:
            if parsed_class.name == "UserManager":
                found_class = parsed_class
                break
        if found_class:
            break
    
    assert found_class is not None, "Class 'UserManager' not found in any module."
    assert isinstance(found_class, Class)
    assert found_class.name == "UserManager", "The parsed class name should be 'UserManager'."
