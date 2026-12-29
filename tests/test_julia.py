# -*- coding: utf-8 -*-
import unittest

from pygments.token import Name, Operator

from pygments_julia import Julia1Lexer


class TestFunctionNames(unittest.TestCase):
    def test_symbol_prefix(self):
        for source, name in [('∇Q(x)', '∇Q'), ('model.∇Q(x)', '∇Q'), ('∇Q.(x)', '∇Q.')]:
            tokens = list(Julia1Lexer().get_tokens(source))
            self.assertIn((Name.Function, name), tokens)

    def test_variable_and_operator(self):
        tokens = list(Julia1Lexer().get_tokens('∇Q = a ×(b + c)'))
        self.assertIn((Name.Variable, '∇Q'), tokens)
        self.assertIn((Operator, '×'), tokens)
