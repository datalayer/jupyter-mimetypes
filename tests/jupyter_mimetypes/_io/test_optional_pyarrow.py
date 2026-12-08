# Copyright (c) 2023-2024 Datalayer, Inc.
#
# BSD 3-Clause License

"""pyarrow is needed only to serialize pandas objects."""

import sys

import pandas as pd
import pytest

from jupyter_mimetypes._io._pandas import _serialize_pandas
from jupyter_mimetypes.api import deserialize_object, serialize_object


def test_pickle_round_trip_without_pyarrow(monkeypatch):
    monkeypatch.setitem(sys.modules, "pyarrow", None)
    data, metadata = serialize_object({"a": 1})
    assert deserialize_object(data, metadata) == {"a": 1}


def test_pandas_without_pyarrow_names_the_extra(monkeypatch):
    monkeypatch.setitem(sys.modules, "pyarrow", None)
    with pytest.raises(ImportError, match=r"jupyter-mimetypes\[pandas\]"):
        _serialize_pandas(pd.DataFrame({"a": [1]}))
