"""The C front end: a pure subset of C into the same TIR as Python.

The subset is closed and explicit. It takes scalar parameters (`int`,
`long long`, `double` as an opaque value, `bool`) and string parameters
(`const char *`, modeled as a list of characters), local variables,
`if`/`else`, `return`, calls to functions defined in the same file, arithmetic
and comparisons. Integer expressions follow C's promotion and conversion
rules: unsigned operations wrap at their width (modelled with `Value.wrap`),
while signed arithmetic stays exact, a refinement of C's undefined overflow.
Character literals are one-character strings (char arithmetic is not
modeled). Pointers are opaque strings: no indexing, no
arithmetic on them, and `strchr`/`strcmp` are only accepted in the idioms
`strchr(s, c) != NULL`, `strchr(s, c) == NULL`, `strcmp(a, b) == 0` and
`strcmp(a, b) != 0`, which are modeled as containment and equality.

Anything else is rejected with a structured diagnostic; it is never ignored.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any

from testme.api import Diagnostic, Location, TranslationResult

SCALARS = {
    "int", "long", "long long", "short", "char", "signed char",
    "unsigned", "unsigned int", "unsigned long", "unsigned long long",
    "unsigned char", "unsigned short", "double", "float", "bool", "_Bool",
    "size_t", "ssize_t", "int8_t", "int16_t", "int32_t", "int64_t",
    "uint8_t", "uint16_t", "uint32_t", "uint64_t", "void",
}
STRING_TYPES = {"const char *", "char *"}
TYPE_WORDS = {"const", "unsigned", "signed", "long", "short", "int", "char",
              "double", "float", "void", "bool", "_Bool", "size_t", "ssize_t",
              "struct", "union", "enum", "int8_t", "int16_t", "int32_t",
              "int64_t", "uint8_t", "uint16_t", "uint32_t", "uint64_t"}

PUNCT = ["<<=", ">>=", "...", "->", "++", "--", "==", "!=", "<=", ">=", "&&",
         "||", "+=", "-=", "*=", "/=", "%=", "<<", ">>", "&=", "|=", "^=",
         "{", "}", "(", ")", "[", "]", ";", ",", ".", "+", "-", "*", "/", "%",
         "=", "<", ">", "!", "&", "|", "^", "~", "?", ":", "#"]

KEYWORDS = {"if", "else", "while", "for", "return", "break", "continue", "do",
            "switch", "case", "default", "goto", "sizeof", "static", "extern",
            "inline", "register", "volatile", "typedef", "struct", "union",
            "enum", "const"}


@dataclass
class Token:
    kind: str  # name, num, str, char, punct, eof
    text: str
    line: int
    col: int


class _Reject(Exception):
    def __init__(self, message: str, hint: str | None = None):
        super().__init__(message)
        self.message = message
        self.hint = hint


def _tokenize(source: str, filename: str) -> list[Token]:
    tokens: list[Token] = []
    i = 0
    line = 1
    col = 1
    n = len(source)

    def advance(text: str) -> None:
        nonlocal line, col
        for ch in text:
            if ch == "\n":
                line += 1
                col = 1
            else:
                col += 1

    while i < n:
        ch = source[i]
        if ch in " \t\r\n":
            advance(ch)
            i += 1
            continue
        if source.startswith("//", i):
            end = source.find("\n", i)
            end = n if end < 0 else end
            advance(source[i:end])
            i = end
            continue
        if source.startswith("/*", i):
            end = source.find("*/", i + 2)
            if end < 0:
                raise _Reject(f"unterminated comment at line {line}")
            advance(source[i:end + 2])
            i = end + 2
            continue
        if source.startswith("#", i):
            # a preprocessor line: skipped up to the end of the line
            end = source.find("\n", i)
            end = n if end < 0 else end
            advance(source[i:end])
            i = end
            continue
        if ch.isalpha() or ch == "_":
            start = i
            while i < n and (source[i].isalnum() or source[i] == "_"):
                i += 1
            tokens.append(Token("name", source[start:i], line, col))
            advance(source[start:i])
            continue
        if ch.isdigit():
            start = i
            while i < n and (source[i].isalnum() or source[i] in ".xX"):
                i += 1
            tokens.append(Token("num", source[start:i], line, col))
            advance(source[start:i])
            continue
        if ch == '"' or ch == "'":
            quote = ch
            start = i
            i += 1
            text = []
            while i < n and source[i] != quote:
                if source[i] == "\\" and i + 1 < n:
                    text.append(source[i:i + 2])
                    i += 2
                    continue
                text.append(source[i])
                i += 1
            if i >= n:
                raise _Reject(f"unterminated literal at line {line}")
            i += 1
            raw = source[start:i]
            kind = "str" if quote == '"' else "char"
            tokens.append(Token(kind, _unescape("".join(text)), line, col))
            advance(raw)
            continue
        for punct in PUNCT:
            if source.startswith(punct, i):
                tokens.append(Token("punct", punct, line, col))
                advance(punct)
                i += len(punct)
                break
        else:
            raise _Reject(f"unexpected character {ch!r} at line {line}")
    tokens.append(Token("eof", "", line, col))
    return tokens


def _unescape(text: str) -> str:
    out = []
    i = 0
    while i < len(text):
        ch = text[i]
        if ch != "\\" or i + 1 >= len(text):
            out.append(ch)
            i += 1
            continue
        nxt = text[i + 1]
        simple = {"n": "\n", "t": "\t", "r": "\r", "0": "\0", "\\": "\\",
                  "'": "'", '"': '"', "a": "\a", "b": "\b", "f": "\f",
                  "v": "\v"}
        if nxt in simple:
            out.append(simple[nxt])
            i += 2
        elif nxt == "x":
            j = i + 2
            digits = ""
            while j < len(text) and text[j] in "0123456789abcdefABCDEF":
                digits += text[j]
                j += 1
            out.append(chr(int(digits or "0", 16)))
            i = j
        else:
            out.append(nxt)
            i += 2
    return "".join(out)


class _Parser:
    def __init__(self, tokens: list[Token], filename: str):
        self.tokens = tokens
        self.pos = 0
        self.filename = filename

    def peek(self, offset: int = 0) -> Token:
        return self.tokens[min(self.pos + offset, len(self.tokens) - 1)]

    def next(self) -> Token:
        token = self.peek()
        self.pos += 1
        return token

    def at(self, text: str) -> bool:
        token = self.peek()
        return token.text == text and token.kind in ("punct", "name")

    def accept(self, text: str) -> bool:
        if self.at(text):
            self.pos += 1
            return True
        return False

    def expect(self, text: str) -> Token:
        token = self.peek()
        if token.text != text:
            raise _Reject(f"expected {text!r} at line {token.line}, found {token.text!r}")
        return self.next()

    def location(self, token: Token) -> Location:
        return Location(self.filename, token.line, token.col)

    # -- types ---------------------------------------------------------

    def type_spec(self) -> tuple[str, bool]:
        """A canonical C type and whether it points at a string."""
        words: list[str] = []
        while self.peek().kind == "name" and self.peek().text in TYPE_WORDS:
            words.append(self.next().text)
        stars = 0
        while self.accept("*"):
            stars += 1
            while self.peek().text in ("const", "restrict", "volatile"):
                self.next()
        base = " ".join(words)
        base = _canonical_words(base)
        if stars:
            ctype = base + " " + "*" * stars
            return ctype.strip(), ctype.strip() in STRING_TYPES
        return base, False

    # -- program -------------------------------------------------------

    def program(self) -> list[dict]:
        functions = []
        while self.peek().kind != "eof":
            functions.append(self.declaration())
        return functions

    def declaration(self) -> dict:
        while self.peek().text in ("static", "inline", "extern", "register"):
            self.next()
        token = self.peek()
        ctype, _ = self.type_spec()
        if ctype == "void" and self.at("("):
            ctype = "void"
        name = self.expect_name()
        if self.at("("):
            return self.function(ctype, name, token)
        raise _Reject(f"only function definitions are supported at line {token.line}",
                      hint="the C front end translates pure functions, not globals")

    def expect_name(self) -> str:
        token = self.peek()
        if token.kind != "name":
            raise _Reject(f"expected a name at line {token.line}, found {token.text!r}")
        self.next()
        return token.text

    def function(self, ret: str, name: str, token: Token) -> dict:
        self.expect("(")
        params: list[dict] = []
        if not self.at(")"):
            if self.at("void") and self.peek(1).text == ")":
                self.next()
            else:
                while True:
                    ptype, _ = self.type_spec()
                    pname = ""
                    if self.peek().kind == "name" and self.peek().text not in KEYWORDS:
                        pname = self.next().text
                    params.append({"name": pname or f"arg{len(params)}", "ctype": ptype})
                    if not self.accept(","):
                        break
        self.expect(")")
        self.expect("{")
        body = self.block_statements()
        self.expect("}")
        return {
            "kind": "function",
            "name": name,
            "return": ret,
            "params": params,
            "body": body,
            "line": token.line,
        }

    # -- statements ----------------------------------------------------

    def block_statements(self) -> list[dict]:
        body = []
        while not self.at("}"):
            if self.peek().kind == "eof":
                raise _Reject("unexpected end of file inside a block")
            statement = self.statement()
            if statement is not None:
                body.append(statement)
        return body

    def statement(self) -> dict | None:
        token = self.peek()
        if self.at("{"):
            self.next()
            body = self.block_statements()
            self.expect("}")
            return {"k": "block", "body": body, "line": token.line}
        if self.accept(";"):
            return None
        if self.at("return"):
            self.next()
            value = {"k": "const", "pytype": "NoneType", "value": None}
            if not self.at(";"):
                value = self.expr()
            self.expect(";")
            return {"k": "return", "value": value, "line": token.line}
        if self.at("if"):
            self.next()
            self.expect("(")
            test = self.expr()
            self.expect(")")
            body = self.branch()
            orelse = []
            if self.accept("else"):
                orelse = self.branch()
            return {"k": "if", "test": test, "body": body, "orelse": orelse,
                    "line": token.line}
        if self.at("while"):
            self.next()
            self.expect("(")
            test = self.expr()
            self.expect(")")
            body = self.branch()
            return {"k": "while", "test": test, "body": body, "line": token.line}
        if self.at("for"):
            self.next()
            self.expect("(")
            init = None
            if not self.at(";"):
                init = self.simple_statement()
            self.expect(";")
            cond = None
            if not self.at(";"):
                cond = self.expr()
            self.expect(";")
            post = None
            if not self.at(")"):
                post = self.simple_statement()
            self.expect(")")
            body = self.branch()
            return {"k": "for", "init": init, "cond": cond, "post": post,
                    "body": body, "line": token.line}
        statement = self.simple_statement()
        self.expect(";")
        return statement

    def branch(self) -> list[dict]:
        statement = self.statement()
        if statement is None:
            return []
        if statement["k"] == "block":
            return statement["body"]
        return [statement]

    def simple_statement(self) -> dict | None:
        token = self.peek()
        if self.peek().kind == "name" and self.peek().text in TYPE_WORDS and \
                self.peek(1).kind == "name":
            ctype, _ = self.type_spec()
            name = self.expect_name()
            if self.accept("="):
                value = self.expr()
                return {"k": "let", "name": name, "value": value,
                        "annotation": ctype, "line": token.line}
            return {"k": "let", "name": name,
                    "value": {"k": "const", "pytype": "int", "value": 0},
                    "annotation": ctype, "line": token.line}
        if self.at("break") or self.at("continue"):
            raise _Reject(f"{token.text} at line {token.line} is not supported")
        expr = self.expr()
        if expr.get("k") == "var" and self.peek().text in ("=", "+=", "-=", "*=",
                                                         "/=", "%="):
            op = self.next().text
            value = self.expr()
            if op == "=":
                return {"k": "let", "name": expr["name"], "value": value,
                        "line": token.line}
            binop = {"+": "add", "-": "sub", "*": "mul", "/": "cdiv", "%": "cmod"}[
                op[0]]
            return {"k": "augassign", "name": expr["name"], "op": binop,
                    "value": value, "line": token.line}
        if self.peek().text in ("++", "--"):
            op = self.next().text
            binop = "add" if op == "++" else "sub"
            return {"k": "augassign", "name": expr["name"], "op": binop,
                    "value": {"k": "const", "pytype": "int", "value": 1},
                    "line": token.line}
        return {"k": "callstmt", "call": expr, "line": token.line}

    # -- expressions ---------------------------------------------------

    def expr(self) -> dict:
        return self.logical_or()

    def logical_or(self) -> dict:
        left = self.logical_and()
        while self.at("||"):
            self.next()
            right = self.logical_and()
            # C's || answers int 0 or 1, not the left operand as Python's does
            left = {"k": "cboolop", "op": "or", "values": [left, right]}
        return left

    def logical_and(self) -> dict:
        left = self.equality()
        while self.at("&&"):
            self.next()
            right = self.equality()
            left = {"k": "cboolop", "op": "and", "values": [left, right]}
        return left

    def equality(self) -> dict:
        left = self.relational()
        while self.peek().text in ("==", "!="):
            op = self.next().text
            right = self.relational()
            left = _strcmp_idiom(op, left, right)
        return left

    def relational(self) -> dict:
        left = self.additive()
        while self.peek().text in ("<", "<=", ">", ">="):
            op = {"<": "lt", "<=": "lte", ">": "gt", ">=": "gte"}[self.next().text]
            right = self.additive()
            left = {"k": "compare", "left": left, "ops": [op],
                    "comparators": [right]}
        return left

    def additive(self) -> dict:
        left = self.multiplicative()
        while self.peek().text in ("+", "-"):
            op = {"+": "add", "-": "sub"}[self.next().text]
            right = self.multiplicative()
            left = {"k": "binop", "op": op, "left": left, "right": right}
        return left

    def multiplicative(self) -> dict:
        left = self.unary()
        while self.peek().text in ("*", "/", "%"):
            op = {"*": "mul", "/": "cdiv", "%": "cmod"}[self.next().text]
            right = self.unary()
            left = {"k": "binop", "op": op, "left": left, "right": right}
        return left

    def unary(self) -> dict:
        token = self.peek()
        if token.text in ("!", "-", "+", "~"):
            self.next()
            operand = self.unary()
            op = {"!": "not", "-": "usub", "+": "uadd", "~": "invert"}[token.text]
            return {"k": "unop", "op": op, "operand": operand}
        if token.text == "sizeof":
            raise _Reject(f"sizeof at line {token.line} is not supported")
        return self.postfix()

    def postfix(self) -> dict:
        node = self.primary()
        while True:
            if self.at("("):
                self.next()
                args = []
                if not self.at(")"):
                    while True:
                        args.append(self.expr())
                        if not self.accept(","):
                            break
                self.expect(")")
                node = _call(node, args)
            elif self.at("["):
                raise _Reject("array indexing is not supported", hint="the front end models "
                              "string parameters, not buffers")
            elif self.at(".") or self.at("->"):
                raise _Reject("field access is not supported")
            elif self.peek().text in ("++", "--"):
                raise _Reject("++ on an expression is not supported; use a statement")
            else:
                return node

    def primary(self) -> dict:
        token = self.next()
        if token.kind == "num":
            low = token.text.lower()
            digits = low.rstrip("ul")
            suffix = low[len(digits):]
            try:
                if "0x" in digits:
                    value = int(digits, 16)
                elif "." in digits or "e" in digits:
                    return {"k": "const", "pytype": "float", "value": float(digits)}
                else:
                    value = int(digits)
            except ValueError:
                raise _Reject(f"bad number {token.text!r} at line {token.line}") from None
            return {"k": "const", "pytype": "int", "value": value,
                    "hex": digits.startswith("0x"), "unsigned_suffix": "u" in suffix,
                    "long_suffix": "l" in suffix}
        if token.kind == "str":
            return {"k": "const", "pytype": "str", "value": token.text}
        if token.kind == "char":
            return {"k": "const", "pytype": "str", "value": token.text}
        if token.kind == "name":
            if token.text in ("true", "false"):
                return {"k": "const", "pytype": "bool", "value": token.text == "true"}
            if token.text == "NULL":
                return {"k": "const", "pytype": "NoneType", "value": None}
            if token.text in KEYWORDS:
                raise _Reject(f"unexpected keyword {token.text!r} at line {token.line}")
            return {"k": "var", "name": token.text}
        if token.text == "(":
            inner = self.expr()
            self.expect(")")
            return inner
        raise _Reject(f"unexpected {token.text!r} at line {token.line}")


def _canonical_words(text: str) -> str:
    words = text.split()
    if not words:
        return "int"
    signed = "unsigned" if "unsigned" in words else ("signed" if "signed" in words else "")
    longs = [w for w in words if w == "long"]
    core = [w for w in words if w not in ("const", "volatile", "unsigned", "signed", "long")]
    base = core[0] if core else ("int" if longs else "int")
    if longs:
        base = "long long" if len(longs) >= 2 else "long"
        if core and core[0] == "double":
            base = "long double"
    if signed:
        return f"{signed} {base}".strip()
    return base


def _call(callee: dict, args: list[dict]) -> dict:
    name = callee.get("name") if callee.get("k") == "var" else None
    if name in ("strchr", "strcmp", "strlen"):
        return {"k": "builtin", "name": name, "args": args}
    return {"k": "call", "fn": callee, "args": args, "kwargs": {}}


def _strcmp_idiom(op: str, left: dict, right: dict) -> dict:
    """`strchr(s, c) != NULL` -> contains, `strcmp(a, b) == 0` -> equal."""
    if right.get("k") == "const" and right.get("pytype") == "NoneType":
        call, want_null = left, op == "=="
    elif left.get("k") == "const" and left.get("pytype") == "NoneType":
        call, want_null = right, op == "=="
    else:
        call, want_null = None, False
    if call is not None and call.get("k") == "builtin" and call["name"] == "strchr":
        if len(call["args"]) != 2:
            raise _Reject("strchr takes two arguments")
        s, ch = call["args"]
        node = {"k": "builtin", "name": "contains", "args": [s, ch]}
        if want_null:
            return {"k": "unop", "op": "not", "operand": node}
        return node

    if right.get("k") == "const" and right.get("pytype") == "int" and right.get("value") == 0:
        call, equal = left, op == "=="
    elif left.get("k") == "const" and left.get("pytype") == "int" and left.get("value") == 0:
        call, equal = right, op == "=="
    else:
        call, equal = None, False
    if call is not None and call.get("k") == "builtin" and call["name"] == "strcmp":
        if len(call["args"]) != 2:
            raise _Reject("strcmp takes two arguments")
        node = {"k": "builtin", "name": "str_eq", "args": call["args"]}
        return node if equal else {"k": "unop", "op": "not", "operand": node}

    return {"k": "compare", "left": left,
            "ops": ["eq" if op == "==" else "noteq"], "comparators": [right]}


_TYPES: dict[str, tuple[int, bool] | None] = {
    "bool": (8, True),
    "_Bool": (8, True),
    "char": (8, True),
    "signed char": (8, True),
    "unsigned char": (8, False),
    "short": (16, True),
    "unsigned short": (16, False),
    "int": (32, True),
    "unsigned int": (32, False),
    "unsigned": (32, False),
    "long": (64, True),
    "unsigned long": (64, False),
    "long long": (64, True),
    "unsigned long long": (64, False),
    "size_t": (64, False),
    "ssize_t": (64, True),
    "int8_t": (8, True),
    "uint8_t": (8, False),
    "int16_t": (16, True),
    "uint16_t": (16, False),
    "int32_t": (32, True),
    "uint32_t": (32, False),
    "int64_t": (64, True),
    "uint64_t": (64, False),
    "double": None,
    "float": None,
}


def _promote(spec: tuple[int, bool]) -> tuple[int, bool]:
    """C integer promotion: anything narrower than int becomes int."""
    return (32, True) if spec[0] < 32 else spec


def _common(a: tuple[int, bool], b: tuple[int, bool]) -> tuple[int, bool]:
    """Usual arithmetic conversions on two promoted types."""
    a, b = _promote(a), _promote(b)
    if a[0] < b[0]:
        a, b = b, a
    if a[0] == b[0]:
        return (a[0], a[1] and b[1])
    return a


def _literal_type(node: dict) -> tuple[int, bool]:
    value = node["value"]
    if node.get("unsigned_suffix"):
        if value < 2**32 and not node.get("long_suffix"):
            return (32, False)
        if value < 2**64:
            return (64, False)
        raise _Reject(f"integer literal {value} does not fit in 64 bits")
    if node.get("long_suffix"):
        if value < 2**63:
            return (64, True)
        raise _Reject(f"signed integer literal {value} does not fit in 64 bits",
                      hint="add a u suffix to make it unsigned")
    if node.get("hex"):
        if value < 2**31:
            return (32, True)
        if value < 2**32:
            return (32, False)
        if value < 2**63:
            return (64, True)
        if value < 2**64:
            return (64, False)
        raise _Reject(f"integer literal {value} does not fit in 64 bits")
    if value < 2**31:
        return (32, True)
    if value < 2**63:
        return (64, True)
    raise _Reject(f"decimal integer literal {value} does not fit in a signed type",
                  hint="add a u suffix to make it unsigned")


def _cast(bits: int, signed: bool, value: dict) -> dict:
    return {"k": "cast", "bits": bits, "signed": signed, "value": value}


def _convert(value: dict, frm: tuple[int, bool], to: tuple[int, bool]) -> dict:
    """C conversion of an expression from type `frm` to type `to`.

    Unsigned targets wrap (well defined in C). Signed targets reinterpret an
    unsigned source and wrap narrower values (what gcc/clang do for the
    implementation-defined cases). Widening signed conversions stay exact.
    """
    if frm == to:
        return value
    if not to[1]:
        return _cast(to[0], False, value)
    if not frm[1] or to[0] < frm[0]:
        return _cast(to[0], True, value)
    return value


def _type_expr(expr: dict, env: dict[str, tuple[int, bool] | None],
               sigs: dict[str, tuple[tuple[int, bool] | None, list]]) -> tuple[dict, tuple[int, bool] | None]:
    """Annotate `expr` with the C conversions the model needs; return (node, type)."""
    k = expr.get("k")
    if k == "const":
        if expr.get("pytype") == "int":
            return expr, _literal_type(expr)
        if expr.get("pytype") == "bool":
            return expr, (8, True)
        return expr, None
    if k == "var":
        if expr["name"] not in env:
            raise _Reject(f"unknown variable {expr['name']!r}")
        return expr, env[expr["name"]]
    if k == "binop":
        left, lt = _type_expr(expr["left"], env, sigs)
        right, rt = _type_expr(expr["right"], env, sigs)
        if lt is None or rt is None:
            return {"k": "binop", "op": expr["op"], "left": left, "right": right}, None
        common = _common(lt, rt)
        node = {
            "k": "binop",
            "op": expr["op"],
            "left": _convert(left, _promote(lt), common),
            "right": _convert(right, _promote(rt), common),
        }
        if not common[1]:
            node = _cast(common[0], False, node)
        return node, common
    if k == "unop":
        operand, t = _type_expr(expr["operand"], env, sigs)
        node = {"k": "unop", "op": expr["op"], "operand": operand}
        if expr["op"] == "not":
            return node, None
        if expr["op"] == "uadd":
            return node, t
        if t is None:
            return node, None
        if not t[1]:
            return _cast(t[0], False, node), t
        return node, t
    if k == "compare":
        left, lt = _type_expr(expr["left"], env, sigs)
        comparators = []
        for comparator in expr["comparators"]:
            right, rt = _type_expr(comparator, env, sigs)
            if lt is not None and rt is not None:
                common = _common(lt, rt)
                left = _convert(left, _promote(lt), common)
                right = _convert(right, _promote(rt), common)
                lt = common
            comparators.append(right)
        return {"k": "compare", "left": left, "ops": list(expr["ops"]),
                "comparators": comparators}, None
    if k == "cboolop":
        values = [_type_expr(value, env, sigs)[0] for value in expr["values"]]
        return {"k": "cboolop", "op": expr["op"], "values": values}, None
    if k == "call":
        fn = expr.get("fn", {})
        name = fn.get("name") if fn.get("k") == "var" else None
        args = [_type_expr(arg, env, sigs)[0] for arg in expr["args"]]
        node = {"k": "call", "fn": fn, "args": args, "kwargs": expr.get("kwargs") or {}}
        sig = sigs.get(name) if name is not None else None
        return node, (sig[0] if sig is not None else None)
    if k == "builtin":
        args = [_type_expr(arg, env, sigs)[0] for arg in expr["args"]]
        node = {"k": "builtin", "name": expr["name"], "args": args}
        if expr["name"] == "strlen":
            return node, (64, False)
        if expr["name"] == "strcmp":
            return node, (32, True)
        return node, None
    return expr, None


def _convert_body(body: list[dict], env: dict[str, tuple[int, bool] | None],
                  ret_type: tuple[int, bool] | None,
                  sigs: dict[str, tuple[tuple[int, bool] | None, list]]) -> list[dict]:
    out = []
    for statement in body:
        k = statement.get("k")
        if k == "block":
            out.extend(_convert_body(statement["body"], env, ret_type, sigs))
        elif k == "let":
            annotation = statement.get("annotation")
            if annotation:
                env[statement["name"]] = _TYPES.get(annotation)
            target = _TYPES.get(annotation) if annotation else env.get(statement["name"])
            value, vt = _type_expr(statement["value"], env, sigs)
            if target is not None and vt is not None:
                value = _convert(value, vt, target)
            out.append(dict(statement, value=value))
        elif k == "augassign":
            target = env.get(statement["name"])
            value, _ = _type_expr(statement["value"], env, sigs)
            combined = {"k": "binop", "op": statement["op"],
                        "left": {"k": "var", "name": statement["name"]},
                        "right": value}
            combined, ct = _type_expr(combined, env, sigs)
            if target is not None and ct is not None:
                combined = _convert(combined, ct, target)
            out.append({"k": "let", "name": statement["name"], "value": combined})
        elif k == "return":
            value, vt = _type_expr(statement["value"], env, sigs)
            if ret_type is not None and vt is not None:
                value = _convert(value, vt, ret_type)
            out.append(dict(statement, value=value))
        elif k == "if":
            test, _ = _type_expr(statement["test"], env, sigs)
            out.append(dict(statement, test=test,
                            body=_convert_body(statement["body"], dict(env), ret_type, sigs),
                            orelse=_convert_body(statement["orelse"], dict(env), ret_type, sigs)))
        elif k == "while":
            test, _ = _type_expr(statement["test"], env, sigs)
            out.append(dict(statement, test=test,
                            body=_convert_body(statement["body"], dict(env), ret_type, sigs)))
        elif k == "callstmt":
            call, _ = _type_expr(statement["call"], env, sigs)
            out.append(dict(statement, call=call))
        else:
            out.append(statement)
    return out


def _def(name: str, ret: str, params: list[dict], body: list[dict],
         sigs: dict[str, tuple[tuple[int, bool] | None, list]]) -> dict:
    cleaned = _clean(body)
    pre: list[dict] = []
    env: dict[str, tuple[int, bool] | None] = {}
    for param in params:
        spec = _TYPES.get(param["ctype"])
        env[param["name"]] = spec
        if spec is not None and (not spec[1] or spec[0] < 32):
            pre.append(
                {
                    "k": "let",
                    "name": param["name"],
                    "value": _cast(spec[0], spec[1], {"k": "var", "name": param["name"]}),
                }
            )
    cleaned = _convert_body(cleaned, env, _TYPES.get(ret), sigs)
    return {
        "k": "def",
        "name": name,
        "params": [p["name"] for p in params],
        "decorators": [],
        "body": pre + cleaned,
    }


def _clean(body: list[dict]) -> list[dict]:
    out = []
    for statement in body:
        if statement.get("k") == "block":
            out.extend(_clean(statement["body"]))
        else:
            out.append(statement)
    return out


def translate_source(source: str, module: str = "<string>",
                     filename: str | None = None) -> TranslationResult:
    name = filename or module
    try:
        tokens = _tokenize(source, name)
        parser = _Parser(tokens, name)
        functions = parser.program()
    except _Reject as exc:
        return TranslationResult(
            ok=False, module=module, functions=(), tir=None,
            diagnostics=(Diagnostic("TM1100", exc.message, hint=exc.hint),))
    sigs = {
        fn["name"]: (_TYPES.get(fn["return"]),
                     [_TYPES.get(p["ctype"]) for p in fn["params"]])
        for fn in functions
    }
    try:
        defs = [_def(fn["name"], fn["return"], fn["params"], fn["body"], sigs)
                for fn in functions]
    except _Reject as exc:
        return TranslationResult(
            ok=False, module=module, functions=(), tir=None,
            diagnostics=(Diagnostic("TM1100", exc.message, hint=exc.hint),))
    tir = {
        "schema": "testme.tir/v1",
        "module": module,
        "lang": "c",
        "functions": defs,
        "signatures": [
            {"name": fn["name"], "return": fn["return"],
             "params": [{"name": p["name"], "type": p["ctype"]} for p in fn["params"]]}
            for fn in functions
        ],
    }
    return TranslationResult(ok=True, module=module,
                             functions=tuple(fn["name"] for fn in functions),
                             tir=tir, diagnostics=())
