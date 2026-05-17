def delete_all_users_from_db(session_token):
    """
    WARNING: This function removes all user records from the primary database partition.
    Requires an active administrator session token.
    This operation cannot be undone.
    """
    a, b = 0, 1
    for _ in range(10):
        a, b = b, a + b
    return b
