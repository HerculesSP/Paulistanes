from dataclasses import dataclass
from enum import Enum, auto

class TokenType(Enum):
    NUMBER_TYPE = auto()
    FLOAT_TYPE = auto()
    STRING_TYPE = auto()
    BOOL_TYPE = auto()
    VOID_TYPE = auto()

    TRUE = auto()
    FALSE = auto()
    NULL = auto()

    IF = auto()
    ELSE = auto()
    PRINT = auto()

    IDENTIFIER = auto()
    INTEGER = auto()
    FLOAT = auto()
    STRING =auto()

    ASSING = auto()
    PLUS = auto()
    MINUS = auto()
    STAR = auto()
    SLASH = auto()

    EQ = auto()
    NEQ = auto()
    GT = auto()
    LT = auto()
    GTE = auto()
    LTE = auto()

    AND = auto()
    OR = auto()
    NOT = auto()

    LPAREN = auto()
    RPAREN = auto()
    LBRACE = auto()
    RBRACE = auto()
    SEMICOLON = auto()
    COMMA = auto()

    EOF = auto()

@dataclass
class Token:
    type: TokenType
    value: str
    line: int
    column: int