import hashlib
import json

class HashGenerator:
    @staticmethod
    def generate(event: dict) -> str:
        normalized = json.dumps(event, sort_keys=True)
        return hashlib.md5(normalized.encode()).hexdigest()