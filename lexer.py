import re
import unicodedata
from tokens import *


class LexerError(Exception):
    pass


def normalize_word(text: str) -> str:
    text = unicodedata.normalize("NFKD", text)
    text = "".join(ch for ch in text if not unicodedata.combining(ch))
    return text.casefold()


KEYWORDS = {
    "numero": TokenType.NUMBER_TYPE,
    "eunsquebrado": TokenType.FLOAT_TYPE,
    "fita": TokenType.STRING_TYPE,
    "vaiounaovai": TokenType.BOOL_TYPE,
    "vazio": TokenType.VOID_TYPE,

    "confirmo": TokenType.TRUE,
    "nemferrando": TokenType.FALSE,
    "nulo": TokenType.NULL,

    "sepa": TokenType.IF,
    "senao": TokenType.ELSE,
    "diga": TokenType.PRINT,

    "e": TokenType.AND,
    "ou": TokenType.OR,
}


TOKEN_SPEC = [
    ("COMMENT",    r"//[^\n]*"),
    ("STRING",     r'"([^"\\]|\\.)*"'),
    ("FLOAT",      r"\d+\.\d+"),
    ("INTEGER",    r"\d+"),
    ("EQ",         r"=="),
    ("NEQ",        r"!="),
    ("GTE",        r">="),
    ("LTE",        r"<="),
    ("NOT",        r"!"),
    ("GT",         r">"),
    ("LT",         r"<"),
    ("ASSIGN",     r"="),
    ("PLUS",       r"\+"),
    ("MINUS",      r"-"),
    ("STAR",       r"\*"),
    ("SLASH",      r"/"),
    ("LPAREN",     r"\("),
    ("RPAREN",     r"\)"),
    ("LBRACE",     r"\{"),
    ("RBRACE",     r"\}"),
    ("SEMICOLON",  r";"),
    ("COMMA",      r","),
    ("IDENTIFIER", r"[^\W\d]\w*"),
    ("NEWLINE",    r"\n"),
    ("SKIP",       r"[ \t]+"),
    ("MISMATCH",   r"."),
]


SIMPLE_TOKEN_TYPES = {
    "EQ": TokenType.EQ,
    "NEQ": TokenType.NEQ,
    "GTE": TokenType.GTE,
    "LTE": TokenType.LTE,
    "GT": TokenType.GT,
    "LT": TokenType.LT,
    "NOT": TokenType.NOT,
    "ASSIGN": TokenType.ASSIGN,
    "PLUS": TokenType.PLUS,
    "MINUS": TokenType.MINUS,
    "STAR": TokenType.STAR,
    "SLASH": TokenType.SLASH,
    "LPAREN": TokenType.LPAREN,
    "RPAREN": TokenType.RPAREN,
    "LBRACE": TokenType.LBRACE,
    "RBRACE": TokenType.RBRACE,
    "SEMICOLON": TokenType.SEMICOLON,
    "COMMA": TokenType.COMMA,
}

class Lexer:
    def __init__(self):
        pattern = "|".join(f"(?P<{name}>{regex})" for name, regex in TOKEN_SPEC)
        self.master_pattern = re.compile(pattern, re.UNICODE)

    def tokenize(self, source_code: str):
        tokens = []
        line = 1
        line_start = 0

        for match in self.master_pattern.finditer(source_code):
            kind = match.lastgroup
            value = match.group()
            column = match.start() - line_start + 1

            if kind == "NEWLINE":
                line += 1
                line_start = match.end()
                continue

            if kind in ("SKIP", "COMMENT"):
                continue

            if kind == "IDENTIFIER":
                normalized = normalize_word(value)
                token_type = KEYWORDS.get(normalized, TokenType.IDENTIFIER)
                tokens.append(Token(token_type, value, line, column))
                continue

            if kind == "INTEGER":
                tokens.append(Token(TokenType.INTEGER, value, line, column))
                continue

            if kind == "FLOAT":
                tokens.append(Token(TokenType.FLOAT, value, line, column))
                continue

            if kind == "STRING":
                tokens.append(Token(TokenType.STRING, value, line, column))
                continue

            if kind in SIMPLE_TOKEN_TYPES:
                tokens.append(Token(SIMPLE_TOKEN_TYPES[kind], value, line, column))
                continue

            if kind == "MISMATCH":
                raise LexerError(
                    f"Caractere inesperado {value!r} na linha {line}, coluna {column}"
                )

        tokens.append(Token(TokenType.EOF, "", line, 1))
        return tokens