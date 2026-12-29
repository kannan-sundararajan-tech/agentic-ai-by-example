"""Hello World: one request to a model, one reply.

Author: Kannan Sundararajan
https://kannan.sundararajan.tech
"""

import os

from any_llm import completion


class HelloWorld:
    """Sends one message to a model and returns the reply."""

    def __init__(self, provider=None, model=None, complete=completion):
        self.provider = provider or os.environ.get("PROVIDER", "openai")
        self.model = model or os.environ.get("MODEL", "gpt-6-luna")
        self._complete = complete

    def run(self, prompt="Say hello to the world in one sentence.") -> str:
        response = self._complete(
            provider=self.provider,
            model=self.model,
            messages=[{"role": "user", "content": prompt}],
        )
        return response.choices[0].message.content


if __name__ == "__main__":
    print(HelloWorld().run())
