# PromptGuard Bot

A lightweight, local-first assistant that checks prompts for common sensitive-data patterns before you share them with AI tools.

## Run

Requires Python 3.9+. No dependencies or API keys.

```bash
python3 bot.py
```

Example:

```text
You: Contact demo@example.com
Bot: Potential sensitive data detected: email (1)
Suggested prompt: Contact [EMAIL REDACTED]
```

## Tests

```bash
python3 -m unittest discover -s tests -v
```

## Scope

This prototype uses regular expressions, not a trained AI model. It runs locally, does not send prompts anywhere, and does not guarantee that all sensitive data will be detected. The CLI accepts single-line prompts; the scanner also supports multiline strings. Avoid entering real secrets into terminal history or logs. Future work: context-aware local model, Arabic patterns, and a web interface.

## Supported patterns

- Email addresses and PEM private keys
- Labeled passwords, API keys and tokens, including quoted values
- Saudi mobile numbers
- Selected Arabic credential labels

Pattern matching can miss sensitive data or produce false positives. Always review the output.
