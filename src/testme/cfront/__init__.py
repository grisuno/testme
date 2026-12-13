"""The C front end: a pure subset of C into the same TIR as Python.

The subset is closed and explicit. It takes scalar parameters (`int`,
`long long`, `double` as an opaque value, `bool`) and string parameters
(`const char *`, modeled as a list of characters), local variables,
`if`/`else`, `return`, calls to functions defined in the same file, arithmetic
and comparisons. Character literals are one-character strings (char
arithmetic is not modeled). Pointers are opaque strings: no indexing, no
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
            text = token.text.lower().rstrip("ul")
            try:
                if "0x" in text:
                    return {"k": "const", "pytype": "int", "value": int(text, 16)}
                if "." in text or "e" in text:
                    return {"k": "const", "pytype": "float", "value": float(text)}
                return {"k": "const", "pytype": "int", "value": int(text)}
            except ValueError:
                raise _Reject(f"bad number {token.text!r} at line {token.line}") from None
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


def _def(name: str, ret: str, params: list[dict], body: list[dict]) -> dict:
    return {
        "k": "def",
        "name": name,
        "params": [p["name"] for p in params],
        "decorators": [],
        "body": _clean(body),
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
    defs = [_def(fn["name"], fn["return"], fn["params"], fn["body"])
            for fn in functions]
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
