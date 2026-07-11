import re
import unicodedata
from tokens import Token, TokenType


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
    "certeza": TokenType.BOOL_TYPE,
    "vazio": TokenType.VOID_TYPE,

    "confirmo": TokenType.TRUE,
    "nemferrando": TokenType.FALSE,
    "nulo": TokenType.NULL,

    "sepa": TokenType.IF,
    "senaojaera": TokenType.ELSE,
    "diga": TokenType.PRINT,

    "mesmacoisaque": TokenType.EQ,
    "nadaaver": TokenType.NEQ,
    "maiorque": TokenType.GT,
    "menorque": TokenType.LT,
    "maiorqueoumesmacoisaque": TokenType.GTE,
    "menorqueoumesmacoisaque": TokenType.LTE,

    "e": TokenType.AND,
    "ou": TokenType.OR,
    "nao": TokenType.NOT,
}


TOKEN_SPEC = [
    ("COMMENT",    r"//[^\n]*"),
    ("STRING",     r'"([^"\\]|\\.)*"'),
    ("FLOAT",      r"\d+\.\d+"),
    ("INTEGER",    r"\d+"),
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