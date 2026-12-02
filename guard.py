"""Local pattern-based redaction. Not a complete DLP system."""
import re

RULES = {
    'private_key': r'-----BEGIN [A-Z ]*PRIVATE KEY-----[\s\S]*?-----END [A-Z ]*PRIVATE KEY-----',
    'secret': r"""(?i)\b(?:api[_ -]?key|password|token)\s*[:=]\s*(?:"[^"\n]*"|'[^'\n]*'|[^\s"',;]+)""",
    'email': r'\b[\w.+-]+@[\w.-]+\.[A-Za-z]{2,}\b',
    'saudi_mobile': r'(?<!\w)(?:\+966|00966|0)[ -]?5(?:[ -]?[0-9]){8}(?!\w)',
    'arabic_secret': r"""(?:كلمة المرور|مفتاح API|رمز الوصول)\s*[:=]\s*(?:"[^"\n]*"|'[^'\n]*'|[^\s"',;]+)""",
}

def inspect(text):
    """Return redacted text and counts, never the matched secrets."""
    findings = []
    for label, pattern in RULES.items():
        text, count = re.subn(pattern, f'[{label.upper()} REDACTED]', text)
        if count:
            findings.append((label, count))
    return text, findings
