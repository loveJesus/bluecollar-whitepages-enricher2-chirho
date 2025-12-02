#!/usr/bin/env python3
# For God so loved the world, that He gave His only begotten Son, that all who believe in Him should not perish but have everlasting life. — John 3:16
"""
Whitepages Enricher - Interactive enrichment tool for contacts.

This script provides utilities to:
1. Get the next contact(s) to enrich
2. Fetch domain info for contacts
3. Save enrichment results back to the database

The actual browser automation is done via Claude's MCP browser tools.
"""

import json
import sys
import argparse
from typing import Optional, Dict, Any, List

from db_utils_chirho import (
    get_pending_contacts_chirho,
    get_contact_by_id_chirho,
    get_contacts_with_website_chirho,
    update_domain_info_chirho,
    update_whitepages_result_chirho,
    update_enrichment_status_chirho,
    get_enrichment_stats_chirho,
    format_contact_for_search_chirho,
    extract_domain_from_url_chirho,
)
from domain_api_chirho import get_domain_info_for_website_chirho


def show_stats_chirho() -> None:
    """Display current enrichment statistics."""
    stats_chirho = get_enrichment_stats_chirho()
    print("\n=== Enrichment Statistics ===")
    for status_chirho, count_chirho in sorted(stats_chirho.items()):
        print(f"  {status_chirho}: {count_chirho}")
    print()


def get_next_contact_chirho(with_website_chirho: bool = False) -> Optional[Dict[str, Any]]:
    """Get the next pending contact to enrich."""
    if with_website_chirho:
        contacts_chirho = get_contacts_with_website_chirho(limit_chirho=1)
    else:
        contacts_chirho = get_pending_contacts_chirho(limit_chirho=1)

    if contacts_chirho:
        return contacts_chirho[0]
    return None


def prepare_contact_for_search_chirho(contact_chirho: Dict[str, Any]) -> Dict[str, Any]:
    """
    Prepare a contact for Whitepages search.
    Fetches domain info if website is available.
    """
    # Get basic search format
    search_data_chirho = format_contact_for_search_chirho(contact_chirho)

    # Try to get domain info if website available
    website_chirho = contact_chirho.get("website_chirho")
    if website_chirho:
        print(f"  Fetching domain info for {website_chirho}...")
        domain_info_chirho = get_domain_info_for_website_chirho(website_chirho)

        if domain_info_chirho.get("success_chirho"):
            # Update database with domain info
            update_domain_info_chirho(contact_chirho["id_chirho"], domain_info_chirho)

            # Add location from domain info if available
            city_chirho = domain_info_chirho.get("city_chirho")
            state_chirho = domain_info_chirho.get("state_chirho")
            if city_chirho and state_chirho:
                search_data_chirho["location_chirho"] = f"{city_chirho}, {state_chirho}"
            elif state_chirho:
                search_data_chirho["location_chirho"] = state_chirho

            # Add description
            if domain_info_chirho.get("description_chirho"):
                search_data_chirho["company_description_chirho"] = domain_info_chirho["description_chirho"]

    return {
        "contact_id_chirho": contact_chirho["id_chirho"],
        "search_data_chirho": search_data_chirho,
        "raw_contact_chirho": contact_chirho,
    }


def show_contact_chirho(contact_id_chirho: Optional[int] = None) -> None:
    """Display contact information ready for Whitepages search."""
    if contact_id_chirho:
        contact_chirho = get_contact_by_id_chirho(contact_id_chirho)
        if not contact_chirho:
            print(f"Contact ID {contact_id_chirho} not found")
            return
    else:
        contact_chirho = get_next_contact_chirho(with_website_chirho=True)
        if not contact_chirho:
            print("No pending contacts found")
            return

    print(f"\n=== Contact ID: {contact_chirho['id_chirho']} ===")
    print(f"Name: {contact_chirho.get('first_name_chirho', '')} {contact_chirho.get('last_name_chirho', '')}")
    print(f"Company: {contact_chirho.get('company_name_chirho', '')}")
    print(f"Title: {contact_chirho.get('title_chirho', '')}")
    print(f"Website: {contact_chirho.get('website_chirho', '')}")
    print(f"Email: {contact_chirho.get('primary_email_chirho', '')}")
    print(f"Status: {contact_chirho.get('enrichment_status_chirho', 'pending')}")

    # Prepare for search
    prepared_chirho = prepare_contact_for_search_chirho(contact_chirho)
    search_data_chirho = prepared_chirho["search_data_chirho"]

    print("\n--- Search Data ---")
    print(f"Full Name: {search_data_chirho['full_name_chirho']}")
    print(f"Location: {search_data_chirho.get('location_chirho', 'Unknown')}")
    print(f"Company: {search_data_chirho['company_chirho']}")

    # Print search instructions
    print("\n--- Whitepages Search Instructions ---")
    print(f"1. Navigate to https://www.whitepages.com")
    print(f"2. Search for: {search_data_chirho['full_name_chirho']}")
    if search_data_chirho.get('location_chirho'):
        print(f"3. Location: {search_data_chirho['location_chirho']}")
    else:
        print(f"3. Location: Try state based on company or leave blank")
    print(f"\nContext to verify match:")
    print(f"  - Works at: {search_data_chirho['company_chirho']}")
    print(f"  - Title: {search_data_chirho['title_chirho']}")
    print()


def save_result_chirho(
    contact_id_chirho: int,
    full_name_chirho: Optional[str] = None,
    current_address_chirho: Optional[str] = None,
    phone_numbers_chirho: Optional[List[str]] = None,
    age_range_chirho: Optional[str] = None,
    other_candidates_chirho: int = 0,
    comments_chirho: Optional[str] = None,
    status_chirho: str = "completed"
) -> bool:
    """Save enrichment result to the database."""
    result_chirho = {
        "full_name_chirho": full_name_chirho,
        "current_address_chirho": current_address_chirho,
        "phone_numbers_chirho": phone_numbers_chirho or [],
        "age_range_chirho": age_range_chirho,
        "other_candidates_count_chirho": other_candidates_chirho,
        "comments_chirho": comments_chirho,
        "source_chirho": "browser_mcp",
    }

    success_chirho = update_whitepages_result_chirho(
        contact_id_chirho,
        result_chirho,
        status_chirho
    )

    if success_chirho:
        print(f"Successfully saved result for contact ID {contact_id_chirho}")
    else:
        print(f"Failed to save result for contact ID {contact_id_chirho}")

    return success_chirho


def mark_skipped_chirho(contact_id_chirho: int, reason_chirho: str = "not_found") -> bool:
    """Mark a contact as skipped (no results found or not searchable)."""
    result_chirho = {
        "skipped_chirho": True,
        "reason_chirho": reason_chirho,
        "source_chirho": "browser_mcp",
    }

    success_chirho = update_whitepages_result_chirho(
        contact_id_chirho,
        result_chirho,
        "skipped"
    )

    if success_chirho:
        print(f"Marked contact ID {contact_id_chirho} as skipped: {reason_chirho}")
    else:
        print(f"Failed to mark contact ID {contact_id_chirho} as skipped")

    return success_chirho


def mark_error_chirho(contact_id_chirho: int, error_chirho: str) -> bool:
    """Mark a contact as having an error during enrichment."""
    result_chirho = {
        "error_chirho": error_chirho,
        "source_chirho": "browser_mcp",
    }

    success_chirho = update_whitepages_result_chirho(
        contact_id_chirho,
        result_chirho,
        "error"
    )

    if success_chirho:
        print(f"Marked contact ID {contact_id_chirho} as error: {error_chirho}")
    else:
        print(f"Failed to mark contact ID {contact_id_chirho} as error")

    return success_chirho


def list_pending_chirho(limit_chirho: int = 10, with_website_chirho: bool = False) -> None:
    """List pending contacts."""
    if with_website_chirho:
        contacts_chirho = get_contacts_with_website_chirho(limit_chirho=limit_chirho)
    else:
        contacts_chirho = get_pending_contacts_chirho(limit_chirho=limit_chirho)

    print(f"\n=== Pending Contacts (showing {len(contacts_chirho)}) ===")
    for contact_chirho in contacts_chirho:
        name_chirho = f"{contact_chirho.get('first_name_chirho', '')} {contact_chirho.get('last_name_chirho', '')}".strip()
        company_chirho = contact_chirho.get('company_name_chirho', '')[:30]
        website_chirho = "Y" if contact_chirho.get('website_chirho') else "N"
        print(f"  ID {contact_chirho['id_chirho']:4d}: {name_chirho:25s} | {company_chirho:30s} | Web: {website_chirho}")
    print()


def main_chirho():
    parser_chirho = argparse.ArgumentParser(
        description="Whitepages Enricher - Interactive contact enrichment tool"
    )

    subparsers_chirho = parser_chirho.add_subparsers(dest="command_chirho", help="Commands")

    # Stats command
    subparsers_chirho.add_parser("stats", help="Show enrichment statistics")

    # List command
    list_parser_chirho = subparsers_chirho.add_parser("list", help="List pending contacts")
    list_parser_chirho.add_argument("--limit", "-l", type=int, default=10, help="Number of contacts to show")
    list_parser_chirho.add_argument("--with-website", "-w", action="store_true", help="Only show contacts with websites")

    # Show command
    show_parser_chirho = subparsers_chirho.add_parser("show", help="Show contact details and search instructions")
    show_parser_chirho.add_argument("--id", "-i", type=int, help="Contact ID (omit for next pending)")

    # Save command
    save_parser_chirho = subparsers_chirho.add_parser("save", help="Save enrichment result")
    save_parser_chirho.add_argument("--id", "-i", type=int, required=True, help="Contact ID")
    save_parser_chirho.add_argument("--name", "-n", type=str, help="Full name from Whitepages")
    save_parser_chirho.add_argument("--address", "-a", type=str, help="Current address")
    save_parser_chirho.add_argument("--phones", "-p", type=str, help="Phone numbers (comma-separated)")
    save_parser_chirho.add_argument("--age", type=str, help="Age range")
    save_parser_chirho.add_argument("--others", type=int, default=0, help="Number of other candidates")
    save_parser_chirho.add_argument("--comments", "-c", type=str, help="Comments/notes")

    # Skip command
    skip_parser_chirho = subparsers_chirho.add_parser("skip", help="Mark contact as skipped")
    skip_parser_chirho.add_argument("--id", "-i", type=int, required=True, help="Contact ID")
    skip_parser_chirho.add_argument("--reason", "-r", type=str, default="not_found", help="Reason for skipping")

    # Error command
    error_parser_chirho = subparsers_chirho.add_parser("error", help="Mark contact as error")
    error_parser_chirho.add_argument("--id", "-i", type=int, required=True, help="Contact ID")
    error_parser_chirho.add_argument("--message", "-m", type=str, required=True, help="Error message")

    args_chirho = parser_chirho.parse_args()

    if args_chirho.command_chirho == "stats":
        show_stats_chirho()

    elif args_chirho.command_chirho == "list":
        list_pending_chirho(args_chirho.limit, args_chirho.with_website)

    elif args_chirho.command_chirho == "show":
        show_contact_chirho(args_chirho.id)

    elif args_chirho.command_chirho == "save":
        phones_chirho = None
        if args_chirho.phones:
            phones_chirho = [p.strip() for p in args_chirho.phones.split(",")]

        save_result_chirho(
            contact_id_chirho=args_chirho.id,
            full_name_chirho=args_chirho.name,
            current_address_chirho=args_chirho.address,
            phone_numbers_chirho=phones_chirho,
            age_range_chirho=args_chirho.age,
            other_candidates_chirho=args_chirho.others,
            comments_chirho=args_chirho.comments,
        )

    elif args_chirho.command_chirho == "skip":
        mark_skipped_chirho(args_chirho.id, args_chirho.reason)

    elif args_chirho.command_chirho == "error":
        mark_error_chirho(args_chirho.id, args_chirho.message)

    else:
        # Default: show stats and next contact
        show_stats_chirho()
        print("Use 'show' to see the next contact to enrich")
        print("Use 'list' to see pending contacts")
        print("Use 'save --id X ...' to save results")
        print("Use 'skip --id X' to skip a contact")
        print()


if __name__ == "__main__":
    main_chirho()
