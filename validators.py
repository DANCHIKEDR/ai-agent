def validate_track_number(track_number: str) -> bool:
    track_number = track_number.strip()

    if not track_number:
        return False

    if not track_number.replace("-", "").isdigit():
        return False

    return True