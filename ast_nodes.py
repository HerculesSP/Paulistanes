from dataclasses import dataclass
from typing import Any, Optional

@dataclass
class Program:
    statements: list

@dataclass
class VarDecl:
    var_type: str
    name: str
    initializer: Any

@dataclass
class Assignment:
    name: str
    value: Any

@dataclass
class PrintStmt:
    expression: Any

@dataclass
class IfStmt:
    condition: Any
    then_block: list
    else_block: Optional[list]

@dataclass
class BinaryExpr:
    left: Any
    operator: int
    right: Any

@dataclass
class UnaryExpr:
    operator: int
    operand: Any

@dataclass
class Literal:
    value: Any

@dataclass
class Variable:
    name: str

@dataclass
class Grouping:
    expression: Any