# Contributing

This repository holds examples for connecting an AI agent to the public DingoDot demo. The DingoDot service itself is
not in this repository; questions about it go to an issue or to ahoj@dingodot.sk.

## Ways to help

1. **Tell us what happened when your agent used DingoDot.** Open
   [Feedback from an AI builder](https://github.com/instarea-sk/dingodot-examples/issues/new?template=builder-feedback.yml):
   what you tried, what worked, what confused your agent, what is missing for a real company.
2. **Confirm a client configuration.** Most configurations in the README are labelled "not yet verified by us". A
   [client configuration report](https://github.com/instarea-sk/dingodot-examples/issues/new?template=client-config.yml)
   with your client version is enough.
3. **Report a demo problem** with the
   [demo problem form](https://github.com/instarea-sk/dingodot-examples/issues/new?template=demo-problem.yml). The
   `X-Request-Id` of the failed response lets us find it.
4. **Add an example** for another client, agent framework or language, as a pull request.

## Rules for examples

- An example runs against the public demo (`https://demo.dingodot.sk/mcp`) with no token and changes nothing.
- No tokens, real company data or personal data, also not in screenshots or logs.
- One folder per client or language, with a short `README.md`: how to run it and what it shows.
- Pin the versions of the libraries it needs.
- A configuration you have not tested yourself is labelled "not yet verified".
- Text and code comments are in English. Result keys of the server are Slovak; translate them through the resource
  `dingodot://glossary/keys` and do not rename them in the example.
- Keep the request rate low: the demo allows 30 requests a minute per address.

## Checks

Every pull request runs `.github/workflows/check.yml`: shell and Python lint, the JSON snippets of the Markdown
files, and a short session against the demo (`scripts/check_demo.py` and `python/demo_client.py`). Run them locally
before you push:

```sh
shellcheck claude-code/*.sh
uvx ruff check .
uv run --script scripts/check_demo.py
cd python && uv run demo_client.py
```

## License

By contributing you agree that your contribution is licensed under the MIT License of this repository.
