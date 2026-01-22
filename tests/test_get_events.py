from globoticket.api import get_event, get_all_events
from globoticket.models import DBEvent

from unittest.mock import patch
from pytest import raises
from fastapi import HTTPException

@patch(target="globoticket.api.get_dbevent", return_value=DBEvent(product_code="Test"))
def test_get_event(mock_get_dbevent):
    assert get_event(id=1, db="Fake db") is mock_get_dbevent.return_value
    #Spying into the mock call
    mock_get_dbevent.assert_called_once_with(1, "Fake db")


@patch(target="globoticket.api.get_dbevent", return_value=None)
def test_get_event_404(mock_get_dbevent):
    with raises(HTTPException) as excinfo:
        get_event(id=1, db=None)
    assert excinfo.value.status_code == 404
    assert excinfo.value.detail == "No product with id 1"
    mock_get_dbevent.assert_called_once_with(1, None)