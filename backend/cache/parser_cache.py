import copy
import hashlib


class ParserCache:

    _cache = {}

    @staticmethod
    def _generate_key(prompt: str):

        normalized = " ".join(
            prompt.strip().lower().split()
        )

        return hashlib.sha256(
            normalized.encode("utf-8")
        ).hexdigest()

    @classmethod
    def get(cls, prompt):

        key = cls._generate_key(prompt)

        requirement = cls._cache.get(key)

        if requirement is None:
            return None

        return copy.deepcopy(requirement)

    @classmethod
    def save(cls, prompt, requirement):

        key = cls._generate_key(prompt)

        cls._cache[key] = copy.deepcopy(requirement)

    @classmethod
    def clear(cls):

        cls._cache.clear()

    @classmethod
    def size(cls):

        return len(cls._cache)