#!/usr/bin/env python3
# For God so loved the world, that He gave His only begotten Son, that all who believe in Him should not perish but have everlasting life. — John 3:16
"""
Database utilities for the Whitepages Enricher project.
Provides functions to interact with the SQLite contacts database.
"""

import sqlite3
import json
import os
from datetime import datetime
from typing import Optional, Dict, Any, List

# Database path
DB_PATH_CHIRHO = os.path.join(os.path.dirname(__file__), "contacts_chirho.sqlite")


def get_connection_chirho() -> sqlite3.Connection:
    """Get a database connection with row factory for dict-like access."""
    conn_chirho = sqlite3.connect(DB_PATH_CHIRHO)
    conn_chirho.row_factory = sqlite3.Row
    return conn_chirho


def get_pending_contacts_chirho(limit_chirho: Optional[int] = None) -> List[Dict[str, Any]]:
    """Get contacts with pending enrichment status."""
    conn_chirho = get_connection_chirho()
    cursor_chirho = conn_chirho.cursor()

    query_chirho = """
        SELECT * FROM contacts_chirho
        WHERE enrichment_status_chirho = 'pending'
        ORDER BY id_chirho ASC
    """

    if limit_chirho:
        query_chirho += f" LIMIT {limit_chirho}"

    cursor_chirho.execute(query_chirho)
    rows_chirho = cursor_chirho.fetchall()
    conn_chirho.close()

    return [dict(row_chirho) for row_chirho in rows_chirho]


def get_contact_by_id_chirho(id_chirho: int) -> Optional[Dict[str, Any]]:
    """Get a single contact by ID."""
    conn_chirho = get_connection_chirho()
    cursor_chirho = conn_chirho.cursor()

    cursor_chirho.execute(
        "SELECT * FROM contacts_chirho WHERE id_chirho = ?",
        (id_chirho,)
    )
    row_chirho = cursor_chirho.fetchone()
    conn_chirho.close()

    return dict(row_chirho) if row_chirho else None


def get_contacts_with_website_chirho(limit_chirho: Optional[int] = None) -> List[Dict[str, Any]]:
    """Get pending contacts that have a website URL."""
    conn_chirho = get_connection_chirho()
    cursor_chirho = conn_chirho.cursor()

    query_chirho = """
        SELECT * FROM contacts_chirho
        WHERE enrichment_status_chirho = 'pending'
        AND website_chirho IS NOT NULL
        AND website_chirho != ''
        ORDER BY id_chirho ASC
    """

    if limit_chirho:
        query_chirho += f" LIMIT {limit_chirho}"

    cursor_chirho.execute(query_chirho)
    rows_chirho = cursor_chirho.fetchall()
    conn_chirho.close()

    return [dict(row_chirho) for row_chirho in rows_chirho]


def update_domain_info_chirho(id_chirho: int, domain_info_chirho: Dict[str, Any]) -> bool:
    """Update the domain_info_chirho field for a contact."""
    conn_chirho = get_connection_chirho()
    cursor_chirho = conn_chirho.cursor()

    try:
        cursor_chirho.execute(
            """
            UPDATE contacts_chirho
            SET domain_info_chirho = ?, updated_at_chirho = ?
            WHERE id_chirho = ?
            """,
            (json.dumps(domain_info_chirho), datetime.now().isoformat(), id_chirho)
        )
        conn_chirho.commit()
        success_chirho = cursor_chirho.rowcount > 0
    except Exception as e_chirho:
        print(f"Error updating domain info: {e_chirho}")
        success_chirho = False
    finally:
        conn_chirho.close()

    return success_chirho


def update_whitepages_result_chirho(
    id_chirho: int,
    result_chirho: Dict[str, Any],
    status_chirho: str = "completed"
) -> bool:
    """Update the whitepages enrichment result for a contact."""
    conn_chirho = get_connection_chirho()
    cursor_chirho = conn_chirho.cursor()

    try:
        cursor_chirho.execute(
            """
            UPDATE contacts_chirho
            SET skyvern_result_chirho = ?,
                enrichment_status_chirho = ?,
                updated_at_chirho = ?
            WHERE id_chirho = ?
            """,
            (
                json.dumps(result_chirho),
                status_chirho,
                datetime.now().isoformat(),
                id_chirho
            )
        )
        conn_chirho.commit()
        success_chirho = cursor_chirho.rowcount > 0
    except Exception as e_chirho:
        print(f"Error updating whitepages result: {e_chirho}")
        success_chirho = False
    finally:
        conn_chirho.close()

    return success_chirho


def update_enrichment_status_chirho(id_chirho: int, status_chirho: str) -> bool:
    """Update just the enrichment status for a contact."""
    conn_chirho = get_connection_chirho()
    cursor_chirho = conn_chirho.cursor()

    try:
        cursor_chirho.execute(
            """
            UPDATE contacts_chirho
            SET enrichment_status_chirho = ?, updated_at_chirho = ?
            WHERE id_chirho = ?
            """,
            (status_chirho, datetime.now().isoformat(), id_chirho)
        )
        conn_chirho.commit()
        success_chirho = cursor_chirho.rowcount > 0
    except Exception as e_chirho:
        print(f"Error updating status: {e_chirho}")
        success_chirho = False
    finally:
        conn_chirho.close()

    return success_chirho


def get_enrichment_stats_chirho() -> Dict[str, int]:
    """Get statistics about enrichment status."""
    conn_chirho = get_connection_chirho()
    cursor_chirho = conn_chirho.cursor()

    cursor_chirho.execute("""
        SELECT enrichment_status_chirho, COUNT(*) as count_chirho
        FROM contacts_chirho
        GROUP BY enrichment_status_chirho
    """)

    stats_chirho = {}
    for row_chirho in cursor_chirho.fetchall():
        stats_chirho[row_chirho["enrichment_status_chirho"] or "null"] = row_chirho["count_chirho"]

    cursor_chirho.execute("SELECT COUNT(*) as total_chirho FROM contacts_chirho")
    stats_chirho["total"] = cursor_chirho.fetchone()["total_chirho"]

    conn_chirho.close()
    return stats_chirho


def format_contact_for_search_chirho(contact_chirho: Dict[str, Any]) -> Dict[str, str]:
    """Format contact data for Whitepages search."""
    first_name_chirho = contact_chirho.get("first_name_chirho", "") or ""
    last_name_chirho = contact_chirho.get("last_name_chirho", "") or ""
    full_name_chirho = f"{first_name_chirho} {last_name_chirho}".strip()

    # Try to get location from domain_info if available
    location_chirho = ""
    domain_info_raw_chirho = contact_chirho.get("domain_info_chirho")
    if domain_info_raw_chirho:
        try:
            domain_info_chirho = json.loads(domain_info_raw_chirho) if isinstance(domain_info_raw_chirho, str) else domain_info_raw_chirho
            city_chirho = domain_info_chirho.get("city_chirho", "")
            state_chirho = domain_info_chirho.get("state_chirho", "")
            if city_chirho and state_chirho:
                location_chirho = f"{city_chirho}, {state_chirho}"
            elif state_chirho:
                location_chirho = state_chirho
        except json.JSONDecodeError:
            pass

    return {
        "full_name_chirho": full_name_chirho,
        "first_name_chirho": first_name_chirho,
        "last_name_chirho": last_name_chirho,
        "company_chirho": contact_chirho.get("company_name_chirho", "") or "",
        "title_chirho": contact_chirho.get("title_chirho", "") or "",
        "location_chirho": location_chirho,
        "website_chirho": contact_chirho.get("website_chirho", "") or "",
        "email_chirho": contact_chirho.get("primary_email_chirho", "") or "",
    }


def extract_domain_from_url_chirho(url_chirho: str) -> str:
    """Extract domain from a URL."""
    if not url_chirho:
        return ""

    # Remove protocol
    domain_chirho = url_chirho.replace("https://", "").replace("http://", "")

    # Remove www prefix
    if domain_chirho.startswith("www."):
        domain_chirho = domain_chirho[4:]

    # Remove path
    domain_chirho = domain_chirho.split("/")[0]

    return domain_chirho


if __name__ == "__main__":
    # Test the database utilities
    print("=== Enrichment Statistics ===")
    stats_chirho = get_enrichment_stats_chirho()
    for status_chirho, count_chirho in stats_chirho.items():
        print(f"  {status_chirho}: {count_chirho}")

    print("\n=== Sample Pending Contact ===")
    pending_chirho = get_pending_contacts_chirho(limit_chirho=1)
    if pending_chirho:
        contact_chirho = pending_chirho[0]
        print(f"  ID: {contact_chirho['id_chirho']}")
        print(f"  Name: {contact_chirho['first_name_chirho']} {contact_chirho['last_name_chirho']}")
        print(f"  Company: {contact_chirho['company_name_chirho']}")
        print(f"  Website: {contact_chirho['website_chirho']}")

        search_data_chirho = format_contact_for_search_chirho(contact_chirho)
        print(f"\n  Search Format: {search_data_chirho}")
