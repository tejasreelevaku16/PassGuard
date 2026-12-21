
from unittest.mock import patch, Mock
import requests

from breach_checker import check_password_breach


def test_password_found_in_breaches():
    fake_response = Mock()
    fake_response.text = (
        "1E4C9B93F3F0682250B6CF8331B7EE68FD8:52373976"
    )

    with patch("breach_checker.requests.get", return_value=fake_response):
        result = check_password_breach("password")

    assert result["status"] == "breached"
    assert result["count"] == 52373976


def test_password_not_found_in_breaches():
    fake_response = Mock()
    fake_response.text = "AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA:10"

    with patch("breach_checker.requests.get", return_value=fake_response):
        result = check_password_breach("password")

    assert result["status"] == "not_found"
    assert result["count"] == 0


def test_only_hash_prefix_is_sent():
    fake_response = Mock()
    fake_response.text = ""

    with patch("breach_checker.requests.get", return_value=fake_response) as mock_get:
        check_password_breach("password")

    expected_url = "https://api.pwnedpasswords.com/range/5BAA6"

    mock_get.assert_called_once()
    assert mock_get.call_args.args[0] == expected_url
    assert mock_get.call_args.kwargs["headers"]["Add-Padding"] == "true"
    assert mock_get.call_args.kwargs["timeout"] == 5


def test_timeout_error():
    with patch(
        "breach_checker.requests.get",
        side_effect=requests.exceptions.Timeout
    ):
        result = check_password_breach("password")

    assert result["status"] == "error"
    assert "timed out" in result["message"].lower()


def test_network_error():
    with patch(
        "breach_checker.requests.get",
        side_effect=requests.exceptions.ConnectionError
    ):
        result = check_password_breach("password")

    assert result["status"] == "error"
    assert "unable to check" in result["message"].lower()
