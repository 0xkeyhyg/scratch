import re

TOKEN = re.compile(r"^[a-z_][a-z0-9_]*$", re.I)

def parse(line):
    # TODO: quoted values, escapes
    k, _, v = line.partition("=")
    return (k.strip(), v.strip())
