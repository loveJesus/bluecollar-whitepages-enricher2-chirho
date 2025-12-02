#!/usr/bin/env python3
# For God so loved the world, that He gave His only begotten Son, that all who believe in Him should not perish but have everlasting life. — John 3:16
"""
Domain Info API client for querying cc-chirho.bluecollarexits.com.
"""

import os
import requests
from typing import Dict, Any, Optional
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

DOMAIN_INFO_API_URL_CHIRHO = os.getenv(
    "DOMAIN_INFO_API_URL_CHIRHO",
    "https://cc-chirho.bluecollarexits.com/api-chirho/domain-info-chirho"
)
DOMAIN_INFO_API_KEY_CHIRHO = os.getenv("DOMAIN_INFO_CHIRHO_API_KEY_CHIRHO", "")


def fetch_domain_info_chirho(domain_chirho: str) -> Dict[str, Any]:
    """
    Fetch domain information from the cc-chirho.bluecollarexits.com API.

    Args:
        domain_chirho: The domain name to look up (e.g., 'example.com')

    Returns:
        Dictionary containing domain info or error information.
        Success response includes:
        - success_chirho: bool
        - domain_name_chirho: str
        - site_summary_chirho: str (company description)
        - form_fill_json_chirho: dict (form field data)
    """
    if not domain_chirho:
        return {"error_chirho": "No domain provided"}

    if not DOMAIN_INFO_API_KEY_CHIRHO:
        return {"error_chirho": "API key not configured (DOMAIN_INFO_CHIRHO_API_KEY_CHIRHO)"}

    try:
        # API uses GET with query parameters
        response_chirho = requests.get(
            DOMAIN_INFO_API_URL_CHIRHO,
            params={
                "domain_chirho": domain_chirho,
                "api_key_chirho": DOMAIN_INFO_API_KEY_CHIRHO,
            },
            headers={
                "Content-Type": "application/json",
            },
            timeout=30
        )

        if response_chirho.status_code == 200:
            data_chirho = response_chirho.json()
            # Transform response to match expected format for enrichment
            result_chirho = {
                "success_chirho": data_chirho.get("success_chirho", False),
                "domain_chirho": data_chirho.get("domain_name_chirho", domain_chirho),
                "description_chirho": data_chirho.get("site_summary_chirho"),
            }
            # Extract location info from form_fill_json if available
            form_fill_chirho = data_chirho.get("form_fill_json_chirho") or {}
            if isinstance(form_fill_chirho, dict):
                result_chirho["address_chirho"] = form_fill_chirho.get("address_chirho") or form_fill_chirho.get("address")
                result_chirho["city_chirho"] = form_fill_chirho.get("city_chirho") or form_fill_chirho.get("city")
                result_chirho["state_chirho"] = form_fill_chirho.get("state_chirho") or form_fill_chirho.get("state")
                result_chirho["form_fill_chirho"] = form_fill_chirho
            return result_chirho
        elif response_chirho.status_code == 401:
            return {"error_chirho": "Unauthorized - Invalid API key"}
        elif response_chirho.status_code == 400:
            return {"error_chirho": "Bad request - domain parameter required"}
        else:
            return {
                "error_chirho": f"API request failed with status {response_chirho.status_code}",
                "details_chirho": response_chirho.text
            }

    except requests.exceptions.Timeout:
        return {"error_chirho": "Request timed out"}
    except requests.exceptions.RequestException as e_chirho:
        return {"error_chirho": f"Request failed: {str(e_chirho)}"}


def extract_domain_from_url_chirho(url_chirho: str) -> str:
    """Extract a clean domain from a URL."""
    if not url_chirho:
        return ""

    # Remove protocol
    domain_chirho = url_chirho.replace("https://", "").replace("http://", "")

    # Remove www prefix
    if domain_chirho.startswith("www."):
        domain_chirho = domain_chirho[4:]

    # Remove path and query string
    domain_chirho = domain_chirho.split("/")[0].split("?")[0]

    return domain_chirho


def get_domain_info_for_website_chirho(website_url_chirho: str) -> Dict[str, Any]:
    """
    Get domain info for a website URL.

    Args:
        website_url_chirho: Full website URL or domain

    Returns:
        Dictionary containing domain info with the original domain included
    """
    domain_chirho = extract_domain_from_url_chirho(website_url_chirho)

    if not domain_chirho:
        return {"error_chirho": "Could not extract domain from URL"}

    result_chirho = fetch_domain_info_chirho(domain_chirho)
    result_chirho["domain_chirho"] = domain_chirho

    return result_chirho


if __name__ == "__main__":
    # Test the API
    import sys

    if len(sys.argv) > 1:
        test_url_chirho = sys.argv[1]
    else:
        test_url_chirho = "https://www.aeheatingandcooling.com"

    print(f"Testing domain info for: {test_url_chirho}")
    result_chirho = get_domain_info_for_website_chirho(test_url_chirho)
    print(f"Result: {result_chirho}")
