import re


STOP_WORDS = {
    "a", "an", "the", "is", "are", "was", "were",
    "be", "been", "being", "by", "in", "on", "at",
    "to", "of", "and", "or", "but", "for", "with",
    "from", "as", "it", "this", "that", "has", "have",
    "had", "do", "does", "did", "first"
}


def normalize(text):
    """Return lowercase words after removing common stop words."""
    words = re.findall(r"\b[a-z0-9]+\b", text.lower())
    return [word for word in words if word not in STOP_WORDS]


def split_claims(answer):
    """Split an answer into sentence-like claims."""
    claims = re.split(r"(?<=[.!?])\s+|\n+", answer.strip())
    return [claim.strip() for claim in claims if claim.strip()]


def classify_claim(claim, reference):
    """
    Classify a claim by lexical overlap with the reference.

    This is a deterministic baseline, not semantic fact verification.
    """
    claim_words = normalize(claim)
    reference_words = set(normalize(reference))

    if not claim_words:
        return "In Between"

    matched_words = set(claim_words) & reference_words
    match_ratio = len(matched_words) / len(set(claim_words))

    if match_ratio == 1:
        return "Supported"
    if match_ratio >= 0.5:
        return "In Between"
    return "Not Supported"


def check_answer(reference, answer):
    """Return a verdict for each claim in the answer."""
    return [
        {"claim": claim, "verdict": classify_claim(claim, reference)}
        for claim in split_claims(answer)
    ]


def main():
    print("=" * 45)
    print("              CLAIM CHECKER")
    print("=" * 45)

    reference = input("\nEnter reference text:\n> ").strip()
    answer = input("\nEnter answer to check:\n> ").strip()

    if not reference or not answer:
        print("\nError: Both reference text and answer are required.")
        return

    results = check_answer(reference, answer)

    print("\n" + "=" * 45)
    print("                 RESULTS")
    print("=" * 45)

    for number, result in enumerate(results, start=1):
        print(f"\nClaim {number}: {result['claim']}")
        print(f"Verdict: {result['verdict']}")

    print("\n" + "=" * 45)


if __name__ == "__main__":
    main()
