import importlib
import sys
from unittest.mock import Mock

import pytest


@pytest.fixture()
def app_module(monkeypatch):
    """Import the existing Flask app without loading its binary model file."""
    import pickle

    fake_model = Mock()
    fake_model.predict.return_value = [0]
    monkeypatch.setattr(pickle, "load", lambda _file: fake_model)

    sys.modules.pop("app", None)
    module = importlib.import_module("app")
    module.app.config.update(TESTING=True)
    module.classifier = fake_model
    yield module
    sys.modules.pop("app", None)


@pytest.fixture()
def client(app_module):
    return app_module.app.test_client()
