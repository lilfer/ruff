#: W605:2:1
regex = '''
\.png$
'''

#: W605:4:6
"""
multi-line
literal
with \_ somewhere
in the middle
"""

#: W605:1:13
(
    "foo \
    bar \. baz"
)
