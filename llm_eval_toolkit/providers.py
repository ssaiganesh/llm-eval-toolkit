from dataclasses import dataclass

@dataclass
class Response:
    text: str
    input_tokens: int = 0
    output_tokens: int = 0

class MockProvider:
    """Deterministic offline provider. Answers a few known prompts,
    echoes otherwise. Lets the whole pipeline run with no API key."""
    name = "mock"
    cost_per_1k_tokens = 0.0
    ANSWERS = {
        "capital of france": "Paris",
        "2+2": "4",
        "return json": '{"name": "Ada", "age": 36}',
        "summarise": "Cats sleep a lot.",
    }
    def complete(self, prompt: str) -> Response:
        low = prompt.lower()
        text = next((v for k, v in self.ANSWERS.items() if k in low), prompt.strip())
        return Response(text=text, input_tokens=len(prompt.split()),
                        output_tokens=len(text.split()))

def get_provider(name: str):
    if name == "mock":
        return MockProvider()
    raise ValueError(f"Unknown provider {name!r}. Add it in providers.py.")
