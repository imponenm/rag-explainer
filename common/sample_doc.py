"""The one fictional page that every mechanics scene follows.

Chunking is done by line here so the overlap is easy to see on screen:
each chunk is 3 lines, and neighbours share 1 line.
"""

URL = "northwind.example/business/pricing"

LINES = [
    "Business Unlimited is $45 per line per month.",
    "Accounts with 5 to 49 lines get 10% off.",
    "Accounts with 50 or more lines get 20% off,",
    "applied automatically to every line.",
    "Discounts need a signed two-year agreement.",
    "Lines added later get the same rate.",
    "Ask your account manager for a quote.",
]

# (first_line, last_line), inclusive. Neighbours overlap by one line.
CHUNKS = [(0, 2), (2, 4), (4, 6)]

TEXT = " ".join(LINES)

_line_start = []
_pos = 0
for _l in LINES:
    _line_start.append(_pos)
    _pos += len(_l) + 1


def line_span(i):
    """(char_start, char_end) of one line within TEXT."""
    return _line_start[i], _line_start[i] + len(LINES[i])


def chunk_span(k):
    a, b = CHUNKS[k]
    return line_span(a)[0], line_span(b)[1]


# Illustrative first values of each chunk's 1,536-number embedding.
VECTORS = [
    "[0.12, -0.48, 0.91, ... , 0.07]",
    "[0.15, -0.44, 0.88, ... , 0.11]",
    "[0.31, -0.20, 0.64, ... , -0.05]",
]

# A few lexemes from each chunk's tsvector (Postgres English stemming).
TSV = [
    "'busi' 'unlimit' '45' 'line' ...",
    "'account' '50' 'line' 'discount' ...",
    "'discount' 'sign' 'agreement' ...",
]
