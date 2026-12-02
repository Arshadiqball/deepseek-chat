# DeepSeek Chat

A DeepSeek chat client shape: the request can ask for reasoning, and the parser keeps the trace beside the answer.

People look this up as `deepseek api github` when they want source code they can run, read, and change.

## Features

- Request body carries model, messages, and a reasoning flag.
- Responses split reasoning content from the final answer.
- A reasoning trace is required when the flag is on.
- The answer is what you show. The trace is what you can inspect.

## Quick start

```bash
python deepseek_chat.py
python test_deepseek_chat.py
```

## Example

```python
from deepseek_chat import DeepSeekChat
c = DeepSeekChat("deepseek-reasoner")
print(c.ask("Why is the sky blue")["reasoning"])
```

## How it fits together

DeepSeekChat.ask() builds the JSON. receive() accepts the response object DeepSeek returns and stores both fields.

## Limits

Add your own request transport. The demo parses a response you already have. No key is stored here.

Python 3.11 or newer. The standard library is the only dependency. This repo does not contain API keys.

## License

MIT
