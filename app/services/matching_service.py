from app.models import Artwork


def calculate_similarity(hash_1: str, hash_2: str) -> float:
    if len(hash_1) != len(hash_2):
        return 0.0

    different_bits = 0

    for bit_1, bit_2 in zip(hash_1, hash_2):
        if bit_1 != bit_2:
            different_bits += 1

    similarity = 1 - different_bits / len(hash_1)

    return round(similarity, 4)


def find_best_match(image_hash: str, artworks: list[Artwork]) -> dict | None:
    if not artworks:
        return None

    best_artwork = None
    best_score = 0.0

    for artwork in artworks:
        score = calculate_similarity(image_hash, artwork.image_hash)

        if score > best_score:
            best_score = score
            best_artwork = artwork

    if best_artwork is None:
        return None

    return {
        "artwork": best_artwork,
        "similarity": best_score,
    }