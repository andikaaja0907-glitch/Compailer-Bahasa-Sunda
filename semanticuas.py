from astuas import *

class SemanticAnalyzer:
    def __init__(self):
        self.symbol_table = {}

    def analyze(self, node):
        if isinstance(node, AssignNode):
            self.symbol_table[node.name] = "number"

        elif isinstance(node, VariableNode):
            if node.name not in self.symbol_table:
                raise Exception(f"Variabel '{node.name}' belum dideklarasikan")