from astuas import *

class Parser:
    def __init__(self, tokens):
        self.tokens = tokens
        self.pos = 0

    def current(self):
        if self.pos < len(self.tokens):
            return self.tokens[self.pos]
        return None

    def eat(self, token_type):
        token = self.current()

        if token and token[0] == token_type:
            self.pos += 1
            return token
        else:
            raise SyntaxError(f"Expected {token_type}")

    def parse_expression(self):
        token = self.current()

        if token[0] == 'NUMBER':
            left = NumberNode(self.eat('NUMBER')[1])

        elif token[0] == 'ID':
            left = VariableNode(self.eat('ID')[1])

        while self.current() and self.current()[0] in ['PLUS','MINUS','MULT','DIV']:
            op = self.eat(self.current()[0])[1]

            if self.current()[0] == 'NUMBER':
                right = NumberNode(self.eat('NUMBER')[1])
            else:
                right = VariableNode(self.eat('ID')[1])

            left = BinOpNode(left, op, right)

        return left

    def parse_statement(self):
        token = self.current()

        if token[0] == 'TULIS':
            self.eat('TULIS')
            value = StringNode(self.eat('STRING')[1])
            return PrintNode(value)

        elif token[0] == 'ANGKA':
            self.eat('ANGKA')
            name = self.eat('ID')[1]
            self.eat('EQUAL')
            value = self.parse_expression()
            return AssignNode(name, value)

        elif token[0] == 'UPAMI':
            self.eat('UPAMI')
            left = VariableNode(self.eat('ID')[1])
            op = self.eat(self.current()[0])[1]
            right = NumberNode(self.eat('NUMBER')[1])

            return IfNode(BinOpNode(left, op, right))

    def parse(self):
        ast = []

        while self.current():
            ast.append(self.parse_statement())

        return ast