from astuas import *

class CodeGenerator:
    def generate(self, node):
        if isinstance(node, PrintNode):
            return f'print({node.value.value})'

        elif isinstance(node, AssignNode):
            return f'{node.name} = {self.generate(node.value)}'

        elif isinstance(node, NumberNode):
            return node.value

        elif isinstance(node, VariableNode):
            return node.name

        elif isinstance(node, BinOpNode):
            return f'{self.generate(node.left)} {node.op} {self.generate(node.right)}'

        elif isinstance(node, IfNode):
            return f'if {self.generate(node.condition)}:'