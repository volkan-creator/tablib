"""Tablib - Command-line Interface table export support.

   Generates a representation for CLI from the dataset.
   Wrapper for tabulate library.
"""

__lazy_modules__ = {"tabulate"}

from tabulate import tabulate as Tabulate


class CLIFormat:
    """ Class responsible to export to CLI Format """
    title = 'cli'
    DEFAULT_FMT = 'plain'

    @classmethod
    def export_set(cls, dataset, **kwargs):
        """Returns CLI representation of a Dataset."""
        rows = dataset._package(dicts=False)
        if dataset.headers:
            kwargs.setdefault('headers', rows.pop(0))
        kwargs.setdefault('tablefmt', cls.DEFAULT_FMT)
        return Tabulate(rows, **kwargs)
