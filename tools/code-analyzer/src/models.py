"""
此文件根据 specs/001-code-analysis-summary/data-model.md 定义了代码分析报告的数据模型。
"""
import datetime
from dataclasses import dataclass, field
from typing import List, Optional


@dataclass
class Parameter:
    """代表一个函数参数。"""
    name: str
    type: str


@dataclass
class Function:
    """代表一个独立的函数或一个类方法。"""
    name: str
    signature: str
    return_type: str
    accessibility: str
    summary: str
    file_path: str
    start_line: int
    end_line: int
    parameters: List[Parameter] = field(default_factory=list)


@dataclass
class Class:
    """代表一个类或结构体。"""
    name: str
    file_path: str
    start_line: int
    end_line: int
    functions: List[Function] = field(default_factory=list)


@dataclass
class Module:
    """代表一个逻辑代码单元，例如一个命名空间或一个源文件。"""
    name: str
    file_path: Optional[str] = None
    functions: List[Function] = field(default_factory=list)
    classes: List[Class] = field(default_factory=list)


@dataclass
class CodeReport:
    """代表一份完整的分析报告。"""
    project_name: str
    language: str
    analysis_date: datetime.datetime
    modules: List[Module] = field(default_factory=list)
