# Agentic AI by Example

Small, runnable programs that teach agentic AI one idea at a time, starting from a single model call and working up to production concerns such as evaluation, cost control, and human approval.

Each example adds exactly one new idea to the one before it. Read them in order, or jump to the level you need.

## The ladder

Checked examples are available; the rest are planned.

**`0-hello`: Talking to a model**

- [x] [hello-world](0-hello/hello-world)
- [ ] system-prompt
- [ ] conversation
- [ ] structured-output

**`1-tools`: Letting the model act**

- [ ] single-tool-call
- [ ] tool-loop
- [ ] react-by-hand

**`2-patterns`: Common agent designs**

- [ ] reflection
- [ ] planning
- [ ] routing
- [ ] agentic-rag

**`3-multi-agent`: Agents working together**

- [ ] handoff
- [ ] orchestrator-workers
- [ ] mcp-tools

**`4-production`: Running agents you can trust**

- [ ] prompt-caching
- [ ] evals
- [ ] approval-gates
- [ ] tracing-and-cost
- [ ] audit-trail

## Quick start

Requires Python 3.11 or later and an API key for a model provider. The examples default to OpenAI.

```
git clone https://github.com/kannan-sundararajan-tech/agentic-ai-by-example.git
cd agentic-ai-by-example/0-hello/hello-world
python3 -m venv .venv
source .venv/bin/activate        # fish: source .venv/bin/activate.fish
pip install -r requirements.txt
export OPENAI_API_KEY=...        # fish: set -x OPENAI_API_KEY ...
python hello.py
```

## How the examples are built

- **Self-contained.** Every example has its own README, pinned requirements, and code. Copy one folder and it runs.
- **Provider-neutral.** Examples call models through [any-llm](https://github.com/mozilla-ai/any-llm), an open-source library from Mozilla.ai that puts many model providers behind one interface in the widely adopted chat completions format. Switch providers with the `PROVIDER` and `MODEL` environment variables. See the [any-llm documentation](https://docs.mozilla.ai/any-llm/) for details.
- **Testable without an API key.** Every example includes a test that replaces the model with a fake, so you can check the logic for free.
- **Honest about limits.** Every README says when the example was last verified and where the technique breaks down.

## License

Code is released under the [MIT License](LICENSE).

## Author

Kannan Sundararajan

https://kannan.sundararajan.tech
