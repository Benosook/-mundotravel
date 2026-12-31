import uuid
from types import SimpleNamespace
from unittest.mock import Mock

import pytest
from fastapi import HTTPException

from app.api.routes.clients import delete_client_endpoint


def session_with_clients(*clients, count=0):
    db = Mock()
    db.scalars.return_value.all.return_value = list(clients)
    db.scalar.return_value = count
    return db


def test_delete_client_without_quotes():
    client = SimpleNamespace(id=uuid.uuid4())
    db = session_with_clients(client)
    delete_client_endpoint(client.id, db)
    db.delete.assert_called_once_with(client)
    db.commit.assert_called_once()


def test_delete_client_with_quotes_requires_replacement():
    client = SimpleNamespace(id=uuid.uuid4())
    db = session_with_clients(client, count=1)
    with pytest.raises(HTTPException) as error:
        delete_client_endpoint(client.id, db)
    assert error.value.status_code == 409
    db.delete.assert_not_called()
    db.commit.assert_not_called()


def test_delete_client_reassigns_before_deletion():
    client = SimpleNamespace(id=uuid.uuid4())
    replacement = SimpleNamespace(id=uuid.uuid4())
    db = session_with_clients(client, replacement, count=2)
    delete_client_endpoint(client.id, db, replacement.id)
    db.execute.assert_called_once()
    db.delete.assert_called_once_with(client)
    db.commit.assert_called_once()
