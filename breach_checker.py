
import hashlib
import requests


def check_password_breach(password, timeout=5):
    # Convert the password into an uppercase SHA-1 hash
    sha1_hash = hashlib.sha1(password.encode("utf-8")).hexdigest().upper()

    # Split the hash into its prefix and suffix
    prefix = sha1_hash[:5]
    suffix = sha1_hash[5:]

    # HIBP range API URL (only the prefix is sent)
    url = f"https://api.pwnedpasswords.com/range/{prefix}"

    try:
        response = requests.get(
            url,
            headers={"Add-Padding": "true"},
            timeout=timeout
        )
        response.raise_for_status()

    except requests.exceptions.Timeout:
        return {
            "status": "error",
            "message": "Request timed out. Please check your internet connection."
        }

    except requests.exceptions.RequestException:
        return {
            "status": "error",
            "message": "Unable to check password breaches. Please try again later."
        }

    # Compare the returned suffixes locally
    for line in response.text.splitlines():
        parts = line.strip().split(":")

        if len(parts) != 2:
            continue

        returned_suffix, count = parts

        if returned_suffix.upper() == suffix:
            return {
                "status": "breached",
                "count": int(count)
            }

    return {
        "status": "not_found",
        "count": 0
    }
