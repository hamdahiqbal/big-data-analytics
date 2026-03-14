# Shim for Python 3.12 where distutils was removed.
# pyspark expects: from distutils.version import LooseVersion
from setuptools._distutils.version import LooseVersion  # type: ignore
