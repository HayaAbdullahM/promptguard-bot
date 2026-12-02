"use strict";
const rules = [
  ["PRIVATE_KEY", /-----BEGIN [A-Z ]*PRIVATE KEY-----[\s\S]*?-----END [A-Z ]*PRIVATE KEY-----/g],
  ["SECRET", /\b(?:api[_ -]?key|password|token)\s*[:=]\s*(?:"[^"\n]*"|'[^'\n]*'|[^\s"',;]+)/gi],
  ["EMAIL", /\b[\w.+-]+@[\w.-]+\.[A-Za-z]{2,}\b/g],
  ["SAUDI_MOBILE", /(?<!\w)(?:\+966|00966|0)[ -]?5(?:[ -]?[0-9]){8}(?!\w)/g],
  ["ARABIC_SECRET", /(?:كلمة المرور|مفتاح API|رمز الوصول)\s*[:=]\s*(?:"[^"\n]*"|'[^'\n]*'|[^\s"',;]+)/g]
];
function redact(input) {
  let text = input;
  const findings = [];
  for (const [label, pattern] of rules) {
    let count = 0;
    text = text.replace(pattern, () => { count++; return "[" + label + " REDACTED]"; });
    if (count) findings.push({label, count});
  }
  return {text, findings};
}
if (typeof module !== "undefined") module.exports = {redact};
if (typeof document !== "undefined") {
  const $ = id => document.getElementById(id);
  const input = $("prompt"), output = $("output"), status = $("status"), list = $("findings"), copy = $("copy");
  let result = null;
  function reset() {
    result = null; copy.disabled = true; output.textContent = "Your result will appear here.";
    list.replaceChildren(); status.textContent = "Ready to scan.";
  }
  input.addEventListener("input", reset);
  $("scan").addEventListener("click", () => {
    if (!input.value.trim()) { reset(); status.textContent = "Enter a prompt first."; return; }
    result = redact(input.value);
    output.textContent = result.text;
    list.replaceChildren();
    const total = result.findings.reduce((sum, item) => sum + item.count, 0);
    status.textContent = total ? total + " potential sensitive match(es). Review the output." : "No matching patterns found. Review before sharing.";
    for (const item of result.findings) {
      const li = document.createElement("li");
      li.textContent = item.label.replaceAll("_", " ") + " — " + item.count;
      list.append(li);
    }
    copy.disabled = false;
  });
  $("example").addEventListener("click", () => { input.value = 'Contact demo@example.com or +966 50 123 4567.\npassword="demo only"\nكلمة المرور: example123'; reset(); input.focus(); });
  $("clear").addEventListener("click", () => { input.value = ""; reset(); input.focus(); });
  copy.addEventListener("click", async () => {
    if (!result) return;
    try { await navigator.clipboard.writeText(result.text); status.textContent = "Redacted text copied."; }
    catch { status.textContent = "Clipboard unavailable. Select and copy the preview manually."; }
  });
}
