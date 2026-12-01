import re
​
def quadratic_builder(expression):
    f1, f2 = ExpressionParser.parse(expression)
    return Quadratic.from_factors(f1, f2).to_string()
​
class Term:
    def __init__(self, coef, var_part, is_first):
        self.coef = coef
        self.var_part = var_part
        self.is_first = is_first
​
    @property
    def is_zero(self):
        return self.coef == 0
​
    def render(self):
        if self.is_zero:
            return ""
        sign = "-" if self.coef < 0 else ("+" if not self.is_first else "")
        mag = abs(self.coef)
        if self.var_part == "":
            body = str(mag)
        else:
            body = ("" if mag == 1 else str(mag)) + self.var_part
        return sign + body
​
​
class Factor:
    PATTERN = re.compile(r"\(([+-]?\d*)([a-z])([+-]\d+)\)")
​
    def __init__(self, raw):
        match = self.PATTERN.fullmatch(raw)
        if not match:
            raise ValueError(f"Invalid factor: {raw}")
        coef_str, self.variable, const_str = match.groups()
        self.coef = self._parse_coef(coef_str)
        self.const = int(const_str)
​
    @staticmethod
    def _parse_coef(s):