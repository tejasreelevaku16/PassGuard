import hashlib
import requests

HIBP_API_URL = "https://api.pwnedpasswords.com/range/{}"


def check_password_breach(password, timeout=5):
    """
    Check password exposure using the HIBP k-anonymity range API.
    Only the first five SHA-1 hash characters are transmitted.
    """

    # Step 1: Generate SHA-1 hash locally
    sha1_hash = hashlib.sha1(
        password.encode("utf-8")
    ).hexdigest().upper()

    # Step 2: Split hash into prefix and suffix
    prefix = sha1_hash[:5]
    suffix = sha1_hash[5:]

    # Step 3: Request only the prefix
    url = HIBP_API_URL.format(prefix)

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

    except Exception:
        return {
            "status": "error",
            "message": "An unexpected error occurred during the breach check."
        }

    # Step 4: Compare suffix locally
    for line in response.text.splitlines():

        try:
            returned_suffix, count = line.strip().split(":")

            if returned_suffix.upper() == suffix:
                return {
                    "status": "breached",
                    "count": int(count)
                }

        except ValueError:
            continue

    # Step 5: No matching suffix found
    return {
        "status": "not_found",
        "count": 0
    }
