from checker import check_answer


REFERENCE = (
    "Python was created by Guido van Rossum. "
    "Python was first released in 1991."
)

EXAMPLES = [
    {
        "name": "Supported example",
        "answer": "Python was created by Guido van Rossum.",
        "expected": "Supported",
    },
    {
        "name": "Not supported example",
        "answer": "The moon is made of cheese.",
        "expected": "Not Supported",
    },
    {
        "name": "In between example",
        "answer": "Python was released in 1995.",
        "expected": "In Between",
    },
]


def main():
    for example in EXAMPLES:
        results = check_answer(REFERENCE, example["answer"])
        actual = results[0]["verdict"] if results else "No claims"

        print(f"\n{example['name']}")
        print(f"Answer:   {example['answer']}")
        print(f"Expected: {example['expected']}")
        print(f"Actual:   {actual}")
        print("PASS" if actual == example["expected"] else "FAIL")


if __name__ == "__main__":
    main()
