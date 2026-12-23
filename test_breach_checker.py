
from unittest.mock import patch, Mock
import requests

from breach_checker import check_password_breach


def create_response(text=""):
    response = Mock()
    response.text = text
    response.raise_for_status.return_value = None
    return response


def test_password_found_in_breaches():
    fake_response = create_response(
        "1E4C9B93F3F0682250B6CF8331B7EE68FD8:52373976"
    )

    with patch(
        "breach_checker.requests.get",
        return_value=fake_response
    ):
        result = check_password_breach("password")

    assert result["status"] == "breached"
    assert result["count"] == 52373976


def test_password_not_found_in_breaches():
    fake_response = create_response(
        "AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA:10"
    )

    with patch(
        "breach_checker.requests.get",
        return_value=fake_response
    ):
        result = check_password_breach("password")

    assert result["status"] == "not_found"
    assert result["count"] == 0


def test_only_hash_prefix_is_sent():
    fake_response = create_response("")

    with patch(
        "breach_checker.requests.get",
        return_value=fake_response
    ) as mock_get:

        check_password_breach("password")

    expected_url = "https://api.pwnedpasswords.com/range/5BAA6"

    mock_get.assert_called_once()

    sent_url = mock_get.call_args.args[0]

    assert sent_url == expected_url
    assert sent_url.endswith("/range/5BAA6")
    assert len(sent_url.split("/")[-1]) == 5
    assert len(sent_url.split("/")[-1]) == 5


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


def test_http_error():
    fake_response = create_response()

    fake_response.raise_for_status.side_effect = (
        requests.exceptions.HTTPError
    )

    with patch(
        "breach_checker.requests.get",
        return_value=fake_response
    ):
        result = check_password_breach("password")

    assert result["status"] == "error"


def test_malformed_api_response():
    fake_response = create_response(
        "INVALID_DATA\n"
        "AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA:10"
    )

    with patch(
        "breach_checker.requests.get",
        return_value=fake_response
    ):
        result = check_password_breach("password")

    assert result["status"] == "not_found"


def test_request_contains_required_headers_and_timeout():
    fake_response = create_response("")

    with patch(
        "breach_checker.requests.get",
        return_value=fake_response
    ) as mock_get:

        check_password_breach("password")

    kwargs = mock_get.call_args.kwargs

    assert kwargs["headers"]["Add-Padding"] == "true"
    assert kwargs["timeout"] == 5
