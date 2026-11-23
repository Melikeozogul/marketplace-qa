from uuid import uuid4


def generate_unique_email(prefix: str = "qa") -> str:
    unique_id = uuid4().hex[:8]

    return f"{prefix}_{unique_id}@example.test"


def generate_unique_title(prefix: str = "Test İlanı") -> str:
    unique_id = uuid4().hex[:8]

    return f"{prefix} {unique_id}"