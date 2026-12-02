import re

RULES = {
    'email': r'\b[\w.+-]+@[\w.-]+\.[A-Za-z]{2,}\b',
    'private_key': r'-----BEGIN [A-Z ]*PRIVATE KEY-----[\s\S]*?-----END [A-Z ]*PRIVATE KEY-----',
    'secret': r'(?i)\b(?:api[_ -]?key|password|token)\s*[:=]\s*["\']?[^\s"\',;]+',
}

def inspect(text):
    findings = []
    for label, pattern in RULES.items():
        text, count = re.subn(pattern, f'[{label.upper()} REDACTED]', text)
        if count:
            findings.append((label, count))
    return text, findings
