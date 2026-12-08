"""`ce registry` commands. The groups are declared in ce/cli.py.

`ce registry search` is a group with its own options, so it is defined in
ce/registry/search/__init__.py. The shared code is in
`ce.implementations.registry`; the download and lookup verbs import it only
when they run, so `ce --help` stays fast.
"""
