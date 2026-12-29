# Hello World

The smallest useful program: send one message to a model and print the reply.

## The idea

A model call is a function call over HTTP. You send a list of messages, each with a role and content, and you get a message back. Everything else in this repository, including agents, is built by repeating this call with more in the list.

The code is one small class, `HelloWorld`. It holds which provider and model to use, and its `run` method makes the call. Later examples grow from this same shape.

## How the model is called

This example does not use a provider's SDK directly. It calls the model through [any-llm](https://github.com/mozilla-ai/any-llm), an open-source library from Mozilla.ai that gives many model providers one interface in the widely used chat completions format. That is why switching from OpenAI to another provider is a matter of changing two settings, not rewriting code.

For more detail, see the [any-llm documentation](https://docs.mozilla.ai/any-llm/) and its [list of supported providers](https://docs.mozilla.ai/any-llm/providers/).

## Run it

Requires Python 3.11 or later. Install into a virtual environment, not into your system Python:

```
python3 -m venv .venv
source .venv/bin/activate        # fish: source .venv/bin/activate.fish
pip install -r requirements.txt
export OPENAI_API_KEY=...        # fish: set -x OPENAI_API_KEY ...
python hello.py
```

If `pip install` fails with `externally-managed-environment`, the virtual environment is not active. Run the `source` line again and retry.

The default model is OpenAI's `gpt-6-luna`. To use a different model, set `MODEL`.

To use a different provider, install its extra, then set `PROVIDER`, `MODEL`, and that provider's API key. For example, for Anthropic:

```
pip install "any-llm-sdk[anthropic]==1.59.3"
export PROVIDER=anthropic
export MODEL=<an Anthropic model name>
export ANTHROPIC_API_KEY=...
python hello.py
```

## Test it without an API key

```
python -m unittest
```

The tests swap the model for a fake that records the request and returns a fixed reply.

## Things to try

- Pass your own prompt: `HelloWorld().run("Say hello in French.")`.
- Run it twice with the same prompt. The replies differ, because model output is not deterministic.
- Unset the API key and run it, to see the error a missing key produces.

## Where it stops

- The model has no memory. A second call knows nothing about the first.
- There is no system prompt, so you have no control over tone or role yet.
- The model can only write text. It cannot look anything up or take an action.

The next examples in this level address each of these in turn.

## Verified

2026-12-28, any-llm-sdk 1.59.3, offline test. Live run against a model: pending.

## Author

Kannan Sundararajan

https://kannan.sundararajan.tech
