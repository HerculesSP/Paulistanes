from dataclasses import dataclass


class TokenType:
    NUMBER_TYPE = 1
    FLOAT_TYPE = 2
    STRING_TYPE = 3
    BOOL_TYPE = 4
    VOID_TYPE = 5

    TRUE = 6
    FALSE = 7
    NULL = 8

    IF = 9
    ELSE = 10
    PRINT = 11

    IDENTIFIER = 12
    INTEGER = 13
    FLOAT = 14
    STRING = 15

    ASSIGN = 16
    PLUS = 17
    MINUS = 18
    STAR = 19
    SLASH = 20

    EQ = 21
    NEQ = 22
    GT = 23
    LT = 24
    GTE = 25
    LTE = 26

    AND = 27
    OR = 28
    NOT = 29

    LPAREN = 30
    RPAREN = 31
    LBRACE = 32
    RBRACE = 33
    SEMICOLON = 34
    COMMA = 35

    EOF = 99


TOKEN_NAMES = {
    1: "NUMBER_TYPE",
    2: "FLOAT_TYPE",
    3: "STRING_TYPE",
    4: "BOOL_TYPE",
    5: "VOID_TYPE",
    6: "TRUE",
    7: "FALSE",
    8: "NULL",
    9: "IF",
    10: "ELSE",
    11: "PRINT",
    12: "IDENTIFIER",
    13: "INTEGER",
    14: "FLOAT",
    15: "STRING",
    16: "ASSIGN",
    17: "PLUS",
    18: "MINUS",
    19: "STAR",
    20: "SLASH",
    21: "EQ",
    22: "NEQ",
    23: "GT",
    24: "LT",
    25: "GTE",
    26: "LTE",
    27: "AND",
    28: "OR",
    29: "NOT",
    30: "LPAREN",
    31: "RPAREN",
    32: "LBRACE",
    33: "RBRACE",
    34: "SEMICOLON",
    35: "COMMA",
    99: "EOF",
}


@dataclass
class Token:
    type: int
    value: str
    line: int
    column: int

    def name(self):
        return TOKEN_NAMES.get(self.type, f"UNKNOWN({self.type})")

    def __repr__(self):
        return (
            f"Token(type={self.name()}, "
            f"value={self.value!r}, "
            f"line={self.line}, "
            f"column={self.column})"
        )