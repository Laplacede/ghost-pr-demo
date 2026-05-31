def write_audit_event(event_type, username, metadata=None):
    metadata = metadata or {}
    return {
        "event_type": event_type,
        "username": username,
        "metadata": metadata
    }
