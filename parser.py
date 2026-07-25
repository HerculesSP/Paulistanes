from ast_nodes import *
from tokens import *

class ParserError(Exception):
    pass

class Parser:
    TYPE_TOKENS = {
        TokenType.NUMBER_TYPE,
        TokenType.FLOAT_TYPE,
        TokenType.STRING_TYPE,
        TokenType.BOOL_TYPE,
        TokenType.VOID_TYPE
    }

    def __init__(self, tokens):
        self.tokens = tokens
        self.current = 0
