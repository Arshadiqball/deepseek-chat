"""DeepSeek chat: reasoning trace plus final answer."""
from __future__ import annotations
from dataclasses import dataclass, field

@dataclass
class DeepSeekChat:
    model: str = "deepseek-reasoner"
    messages: list[dict] = field(default_factory=list)
    def ask(self, prompt: str, reasoning: bool = True) -> dict:
        text = str(prompt).strip()
        if not text:
            raise ValueError("prompt required")
        self.messages.append({"role": "user", "content": text})
        return {"model": self.model, "messages": list(self.messages), "reasoning": bool(reasoning)}
    def receive(self, payload: dict) -> dict:
        answer = str(payload.get("content", "")).strip()
        trace = str(payload.get("reasoning_content", "")).strip()
        if not answer:
            raise ValueError("answer required")
        if self.messages and payload.get("reasoning", True) and not trace:
            raise ValueError("reasoning trace required")
        self.messages.append({"role": "assistant", "content": answer, "reasoning": trace})
        return {"content": answer, "reasoning": trace}

def main() -> None:
    chat = DeepSeekChat()
    chat.ask("Why is the sky blue")
    print(chat.receive({"content": "Scattering.", "reasoning_content": "Compare wavelengths."})["content"])

if __name__ == "__main__":
    main()
