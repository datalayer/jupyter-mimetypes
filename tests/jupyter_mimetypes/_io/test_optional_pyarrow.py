# Copyright (c) 2023-2024 Datalayer, Inc.
#
# BSD 3-Clause License

import sys

import pandas as pd
import pytest

from jupyter_mimetypes import deserialize_object, serialize_object


def test_pickle_round_trip_without_pyarrow(monkeypatch):
    monkeypatch.setitem(sys.modules, "pyarrow", None)
    obj = {"a": 1}
    assert deserialize_object(*serialize_object(obj)) == obj


def test_arrow_requires_the_pandas_extra(monkeypatch):
    dataframe = pd.DataFrame({"a": [1]})
    data, metadata = serialize_object(dataframe)
    monkeypatch.setitem(sys.modules, "pyarrow", None)

    with pytest.raises(ValueError, match=r"jupyter-mimetypes\[pandas\]"):
        serialize_object(dataframe)
    with pytest.raises(ValueError, match=r"jupyter-mimetypes\[pandas\]"):
        deserialize_object(data, metadata)
