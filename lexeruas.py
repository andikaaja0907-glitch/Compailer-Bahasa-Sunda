import re

tokens = [
    ('TULIS', r'tulis'),
    ('ANGKA', r'angka'),
    ('UPAMI', r'upami'),
    ('LAMUN', r'lamun'),

    ('EQEQ', r'=='),
    ('EQUAL', r'='),
    ('GT', r'>'),
    ('LT', r'<'),

    ('PLUS', r'\+'),
    ('MINUS', r'-'),
    ('MULT', r'\*'),
    ('DIV', r'/'),

    ('NUMBER', r'\d+'),
    ('STRING', r'"[^"]*"'),
    ('ID', r'[a-zA-Z_][a-zA-Z0-9_]*'),
]

def lexer(code):
    pos = 0
    result = []

    while pos < len(code):
        match = None

        for token_name, pattern in tokens:
            regex = re.compile(pattern)
            match = regex.match(code, pos)

            if match:
                result.append((token_name, match.group()))
                pos = match.end()
                break

        if not match:
            if code[pos].isspace():
                pos += 1
                continue
            raise SyntaxError(f"Karakter ilegal: {code[pos]}")

    return result