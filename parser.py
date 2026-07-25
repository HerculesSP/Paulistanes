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

    def previous (self):
        return self.tokens[self.current - 1]

    def peek(self):
        return self.tokens[self.current]

    def is_at_end(self):
        return self.peek().type == TokenType.EOF

    def advance(self):
        if not self.is_at_end():
            self.current += 1
        return self.previous()

    def check(self, token_type):
        if self.is_at_end():
            return token_type == TokenType.EOF
        return self.peek().type == token_type

    def check_next(self, token_type):
        if self.current + 1 >= len(self.tokens):
            return False
        return self.tokens[self.current + 1].type == token_type

    def check_any(self, *types):
        return any(self.check(token_type) for token_type in types)

    def expect(self, token_type, message):
        if self.check(token_type):
            return self.advance()
        token = self.peek()
        token_name = TOKEN_NAMES.get(token_type, str(token_type))
        raise ParserError(
            f"{message}. Encontrado '{token.value}' na linha {token.line}, coluna {token.column}"
        )

    def match(self, *types):
        for token_type in types:
            if self.check(token_type):
                self.advance()
                return True
        return False


