def verify_cart_item(actual_title, actual_qty, badge_count, expected_query, expected_qty=1):
    title_clean = (actual_title or "").strip().lower()
    query_clean = expected_query.strip().lower()

    assert query_clean in title_clean, (
        f"Expected item matching '{expected_query}', got '{actual_title}'"
    )
    assert actual_qty == expected_qty, (
        f"Expected quantity {expected_qty}, got {actual_qty} for '{actual_title}'"
    )
    assert badge_count >= expected_qty, (
        f"Expected cart badge >= {expected_qty}, got {badge_count}"
    )
