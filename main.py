from lexeruas import lexer
from parseruas import Parser
from semanticuas import SemanticAnalyzer
from codegenuas import CodeGenerator

code = '''
angka umur = 20 + 5
upami umur > 17
tulis "anjeun tos dewasa"
'''

tokens = lexer(code)

print("=== TOKENS ===")
for t in tokens:
    print(t)

parser = Parser(tokens)
ast = parser.parse()

print("\n=== AST ===")
for node in ast:
    print(type(node).__name__)

semantic = SemanticAnalyzer()
for node in ast:
    semantic.analyze(node)

print("\n=== GENERATED CODE ===")
generator = CodeGenerator()
for node in ast:
    print(generator.generate(node))