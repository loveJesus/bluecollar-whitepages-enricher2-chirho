#!/usr/bin/env python3
# For God so loved the world, that He gave His only begotten Son, that all who believe in Him should not perish but have everlasting life. — John 3:16
"""
Batch Processor for Whitepages Enrichment.

This module provides functions to be called by Claude's browser MCP tools
for processing contacts in batches.

Usage:
    This script is designed to be used interactively with Claude's browser tools.
    Call the functions from Claude to:
    1. Get the next batch of contacts to process
    2. Save results as they are found
    3. Track progress across the batch
"""

import json
import sys
from typing import Optional, Dict, Any, List
from datetime import datetime

from db_utils_chirho import (
    get_pending_contacts_chirho,
    get_contact_by_id_chirho,
    get_contacts_with_website_chirho,
    update_domain_info_chirho,
    update_whitepages_result_chirho,
    get_enrichment_stats_chirho,
    format_contact_for_search_chirho,
)
from domain_api_chirho import get_domain_info_for_website_chirho


def get_batch_chirho(batch_size_chirho: int = 10, with_website_chirho: bool = True) -> List[Dict[str, Any]]:
    """
    Get a batch of pending contacts for processing.

    Args:
        batch_size_chirho: Number of contacts to retrieve
        with_website_chirho: Only get contacts with website URLs

    Returns:
        List of contact dictionaries with search data prepared
    """
    if with_website_chirho:
        contacts_chirho = get_contacts_with_website_chirho(limit_chirho=batch_size_chirho)
    else:
        contacts_chirho = get_pending_contacts_chirho(limit_chirho=batch_size_chirho)

    batch_chirho = []
    for contact_chirho in contacts_chirho:
        # Format for search
        search_data_chirho = format_contact_for_search_chirho(contact_chirho)

        batch_chirho.append({
            "id_chirho": contact_chirho["id_chirho"],
            "full_name_chirho": search_data_chirho["full_name_chirho"],
            "first_name_chirho": search_data_chirho["first_name_chirho"],
            "last_name_chirho": search_data_chirho["last_name_chirho"],
            "company_chirho": search_data_chirho["company_chirho"],
            "title_chirho": search_data_chirho["title_chirho"],
            "website_chirho": search_data_chirho["website_chirho"],
            "email_chirho": search_data_chirho["email_chirho"],
            "location_chirho": search_data_chirho["location_chirho"],
        })

    return batch_chirho


def enrich_domain_chirho(contact_id_chirho: int) -> Dict[str, Any]:
    """
    Fetch domain info for a contact and update the database.

    Args:
        contact_id_chirho: The contact ID to enrich

    Returns:
        Domain info dictionary or error info
    """
    contact_chirho = get_contact_by_id_chirho(contact_id_chirho)
    if not contact_chirho:
        return {"error_chirho": f"Contact {contact_id_chirho} not found"}

    website_chirho = contact_chirho.get("website_chirho")
    if not website_chirho:
        return {"error_chirho": "Contact has no website"}

    # Fetch domain info
    domain_info_chirho = get_domain_info_for_website_chirho(website_chirho)

    if domain_info_chirho.get("success_chirho"):
        # Update database
        update_domain_info_chirho(contact_id_chirho, domain_info_chirho)

    return domain_info_chirho


def save_whitepages_result_chirho(
    contact_id_chirho: int,
    full_name_chirho: Optional[str] = None,
    current_address_chirho: Optional[str] = None,
    phone_numbers_chirho: Optional[List[str]] = None,
    age_range_chirho: Optional[str] = None,
    other_candidates_chirho: int = 0,
    confidence_chirho: str = "high",
    comments_chirho: Optional[str] = None,
) -> Dict[str, Any]:
    """
    Save Whitepages enrichment result for a contact.

    Args:
        contact_id_chirho: Contact ID to update
        full_name_chirho: Full name as shown on Whitepages
        current_address_chirho: Current address from Whitepages
        phone_numbers_chirho: List of phone numbers found
        age_range_chirho: Age range (e.g., "45-49")
        other_candidates_chirho: Number of other possible matches
        confidence_chirho: Match confidence (high, medium, low)
        comments_chirho: Any notes about the result

    Returns:
        Success/failure status
    """
    result_chirho = {
        "full_name_chirho": full_name_chirho,
        "current_address_chirho": current_address_chirho,
        "phone_numbers_chirho": phone_numbers_chirho or [],
        "age_range_chirho": age_range_chirho,
        "other_candidates_count_chirho": other_candidates_chirho,
        "confidence_chirho": confidence_chirho,
        "comments_chirho": comments_chirho,
        "source_chirho": "browser_mcp",
        "enriched_at_chirho": datetime.now().isoformat(),
    }

    success_chirho = update_whitepages_result_chirho(
        contact_id_chirho,
        result_chirho,
        "completed"
    )

    return {
        "success_chirho": success_chirho,
        "contact_id_chirho": contact_id_chirho,
        "status_chirho": "completed" if success_chirho else "error",
    }


def mark_not_found_chirho(
    contact_id_chirho: int,
    reason_chirho: str = "not_found",
    comments_chirho: Optional[str] = None,
) -> Dict[str, Any]:
    """
    Mark a contact as not found on Whitepages.

    Args:
        contact_id_chirho: Contact ID to update
        reason_chirho: Reason code (not_found, too_common, no_match, etc.)
        comments_chirho: Additional notes

    Returns:
        Success/failure status
    """
    result_chirho = {
        "skipped_chirho": True,
        "reason_chirho": reason_chirho,
        "comments_chirho": comments_chirho,
        "source_chirho": "browser_mcp",
        "processed_at_chirho": datetime.now().isoformat(),
    }

    success_chirho = update_whitepages_result_chirho(
        contact_id_chirho,
        result_chirho,
        "skipped"
    )

    return {
        "success_chirho": success_chirho,
        "contact_id_chirho": contact_id_chirho,
        "status_chirho": "skipped" if success_chirho else "error",
    }


def get_progress_chirho() -> Dict[str, Any]:
    """
    Get current enrichment progress statistics.

    Returns:
        Dictionary with counts by status
    """
    stats_chirho = get_enrichment_stats_chirho()

    total_chirho = stats_chirho.get("total", 0)
    completed_chirho = stats_chirho.get("completed", 0)
    skipped_chirho = stats_chirho.get("skipped", 0)
    pending_chirho = stats_chirho.get("pending", 0)
    error_chirho = stats_chirho.get("error", 0)

    processed_chirho = completed_chirho + skipped_chirho + error_chirho
    progress_pct_chirho = (processed_chirho / total_chirho * 100) if total_chirho > 0 else 0

    return {
        "total_chirho": total_chirho,
        "completed_chirho": completed_chirho,
        "skipped_chirho": skipped_chirho,
        "pending_chirho": pending_chirho,
        "error_chirho": error_chirho,
        "processed_chirho": processed_chirho,
        "progress_percent_chirho": round(progress_pct_chirho, 1),
    }


def print_batch_summary_chirho(batch_chirho: List[Dict[str, Any]]) -> None:
    """Print a summary of contacts in a batch."""
    print(f"\n=== Batch of {len(batch_chirho)} Contacts ===")
    for i_chirho, contact_chirho in enumerate(batch_chirho, 1):
        print(f"{i_chirho}. ID {contact_chirho['id_chirho']}: {contact_chirho['full_name_chirho']}")
        print(f"   Company: {contact_chirho['company_chirho']}")
        if contact_chirho['location_chirho']:
            print(f"   Location: {contact_chirho['location_chirho']}")
        print()


if __name__ == "__main__":
    import argparse

    parser_chirho = argparse.ArgumentParser(
        description="Batch processor for Whitepages enrichment"
    )

    subparsers_chirho = parser_chirho.add_subparsers(dest="command_chirho")

    # Progress command
    subparsers_chirho.add_parser("progress", help="Show enrichment progress")

    # Batch command
    batch_parser_chirho = subparsers_chirho.add_parser("batch", help="Get next batch of contacts")
    batch_parser_chirho.add_argument("--size", "-s", type=int, default=10, help="Batch size")
    batch_parser_chirho.add_argument("--json", "-j", action="store_true", help="Output as JSON")

    # Domain command
    domain_parser_chirho = subparsers_chirho.add_parser("domain", help="Fetch domain info for contact")
    domain_parser_chirho.add_argument("--id", "-i", type=int, required=True, help="Contact ID")

    args_chirho = parser_chirho.parse_args()

    if args_chirho.command_chirho == "progress":
        progress_chirho = get_progress_chirho()
        print("\n=== Enrichment Progress ===")
        print(f"  Total contacts: {progress_chirho['total_chirho']}")
        print(f"  Completed: {progress_chirho['completed_chirho']}")
        print(f"  Skipped: {progress_chirho['skipped_chirho']}")
        print(f"  Errors: {progress_chirho['error_chirho']}")
        print(f"  Pending: {progress_chirho['pending_chirho']}")
        print(f"  Progress: {progress_chirho['progress_percent_chirho']}%")
        print()

    elif args_chirho.command_chirho == "batch":
        batch_chirho = get_batch_chirho(batch_size_chirho=args_chirho.size)
        if args_chirho.json:
            print(json.dumps(batch_chirho, indent=2))
        else:
            print_batch_summary_chirho(batch_chirho)

    elif args_chirho.command_chirho == "domain":
        result_chirho = enrich_domain_chirho(args_chirho.id)
        print(json.dumps(result_chirho, indent=2))

    else:
        # Default: show progress
        progress_chirho = get_progress_chirho()
        print("\n=== Enrichment Progress ===")
        print(f"  Total: {progress_chirho['total_chirho']}")
        print(f"  Completed: {progress_chirho['completed_chirho']} | Skipped: {progress_chirho['skipped_chirho']} | Pending: {progress_chirho['pending_chirho']}")
        print(f"  Progress: {progress_chirho['progress_percent_chirho']}%")
        print("\nCommands: progress, batch, domain")
        print()
