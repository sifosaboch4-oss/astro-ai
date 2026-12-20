import json
import re
import unicodedata
from pathlib import Path

LEXICON_PATH = Path(__file__).with_name("lexicon.json")


def normalize(text):
    text = unicodedata.normalize("NFKC", text).lower()
    text = "".join(
        c for c in unicodedata.normalize("NFD", text)
        if unicodedata.category(c) != "Mn"
    )
    text = re.sub(r"[^\w\s-]", " ", text)
    return re.sub(r"\s+", " ", text).strip()


class AstroLexicon:
    def __init__(self):
        with LEXICON_PATH.open("r", encoding="utf-8") as file:
            self.concepts = json.load(file)["concepts"]

    def understand(self, prompt):
        normalized_prompt = normalize(prompt)
        tokens = normalized_prompt.split()
        expanded_tokens = []

        for token in tokens:
            variants = {token}
            current = token

            for _ in range(3):
                if len(current) > 3 and current[0] in "وفبكل":
                    current = current[1:]
                    variants.add(current)
                elif len(current) > 4 and current.startswith("ال"):
                    current = current[2:]
                    variants.add(current)
                else:
                    break

            expanded_tokens.append(variants)

        prompt_variants = {normalized_prompt}
        import itertools
        for combination in itertools.product(*expanded_tokens):
            prompt_variants.add(" ".join(combination))

        results = []

        for concept in self.concepts:
            for term in concept["terms"]:
                normalized_term = normalize(term)
                pattern = r"(?<!\w)" + re.escape(normalized_term) + r"(?!\w)"

                if any(re.search(pattern, variant) for variant in prompt_variants):
                    results.append({
                        "id": concept["id"],
                        "meaning": concept["meaning"],
                        "category": concept["category"],
                        "related": concept["related"]
                    })
                    break

        return {
            "understood_concepts": results,
            "categories": sorted({item["category"] for item in results}),
            "concept_count": len(results)
        }


astro_lexicon = AstroLexicon()
