import re
import unicodedata
from tokens import Token, TokenType

class LexerError(Exception):
    pass

def normalize_word(text: str) -> str:
    decomposed = unicodedata.normalize("NFKC", text)
    without_accents = "".join(
        ch for ch in decomposed
        if not unicodedata.combining(ch)
    )
    return without_accents.casefold()

class Lexer:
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
        "maioroumesmacoisaque": TokenType.GTE,
        "menoroumesmacoisaque": TokenType.LTE,

        "e": TokenType.AND,
        "ou": TokenType.OR,
        "nao": TokenType.NOT
    }

    TOKEN_SPEC = [
        ("COMMENT",   r"//[^\n]*"),
        ("STRING",    r'"([^"\\]|\\.)*"'),
        ("FLOAT",     r"\d+\.\d+"),
        ("INTEGER",   r"\d+"),
        ("ASSIGN",    r"="),
        ("PLUS",      r"\+"),
        ("MINUS",     r"-"),
        ("STAR",      r"\*"),
        ("SLASH",     r"/"),
        ("LPAREN",    r"\("),
        ("RPAREN",    r"\)"),
        ("LBRACE",    r"\{"),
        ("RBRACE",    r"\}"),
        ("SEMICOLON", r";"),
        ("COMMA",     r","),
        ("IDENTIFIER", r"[^\W\d]\w*"),
        ("NEWLINE",   r"\n"),
        ("SKIP",      r"[ \t]+"),
        ("MISMATCH",  r"."),
    ]



