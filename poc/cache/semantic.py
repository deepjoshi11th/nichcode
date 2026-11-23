import hashlib
from upstash_vector import Index
from upstash_vector.types import QueryMode

class SemanticCache:
    def __init__(self, min_proximity: float=0.92, namespace: str="default") -> None:
        self.index = Index.from_env()
        self.min_proximity = min_proximity
        self.namespace = namespace

    def get(self, prompt:str):
        result = self.index.query(
            data=prompt,
            top_k=1,
            include_metadata=True,
            namespace=self.namespace,
            query_mode=QueryMode.DENSE
        )
        if result and result[0].score > self.min_proximity:
            return result[0].metadata.get("response")
        return None


    def set(self, prompt:str, response:str):
        prompt_id = hashlib.sha256(prompt.encode("utf-8")).hexdigest()
        self.index.upsert(
            vectors=[
                {
                    "id": prompt_id,
                    "data": prompt,
                    "metadata": {"prompt": prompt, "response": response}
                }
            ],
            namespace=self.namespace,
        )

cache = SemanticCache(min_proximity=0.92)

def main():
    prompt = "how old the pyramid?"
    cached_reponse = cache.get(prompt)
    if cached_reponse is not None:
        print("cached", cached_reponse)
    else:
        cache.set("what is the age of the pyramid?", "83 years is the age of the pyramid")

if __name__ == "__main__":
    main()
