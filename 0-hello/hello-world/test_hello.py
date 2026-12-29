"""Runs without an API key: the model call is replaced by a fake.

Author: Kannan Sundararajan
https://kannan.sundararajan.tech
"""

import unittest
from types import SimpleNamespace

from hello import HelloWorld


class FakeModel:
    """Stands in for the model: records the request, returns a fixed reply."""

    def __init__(self, reply):
        self.reply = reply
        self.request = None

    def __call__(self, **request):
        self.request = request
        message = SimpleNamespace(content=self.reply)
        return SimpleNamespace(choices=[SimpleNamespace(message=message)])


class HelloWorldTest(unittest.TestCase):
    def test_returns_the_model_reply(self):
        fake = FakeModel("Hello, world!")
        hello = HelloWorld(provider="openai", model="any-model", complete=fake)
        self.assertEqual(hello.run(), "Hello, world!")

    def test_sends_one_user_message(self):
        fake = FakeModel("Hi")
        HelloWorld(provider="openai", model="any-model", complete=fake).run("Greet me")
        self.assertEqual(fake.request["messages"], [{"role": "user", "content": "Greet me"}])
        self.assertEqual(fake.request["model"], "any-model")


if __name__ == "__main__":
    unittest.main()
