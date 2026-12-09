import testme.api as tm

source = """
def double(x):
    return x * 2
"""

result = tm.translate(source)
tm.emit(result.to_json())
