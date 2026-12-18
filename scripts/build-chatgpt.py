"""Build the portable OpenAI submission from an explicit list of public files."""
import json
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

ROOT = Path(__file__).resolve().parents[1]
ORIGIN = "https://data.stalkchain.com"
SKILLS = ("token-check", "smart-money-radar", "trader-check", "portfolio-review", "price-alerts")


def validate(files):
    metadata = json.loads(files["plugin.json"])["extensions"]["com.openai"]
    servers = json.loads(files["mcp.json"])["mcpServers"]
    server = servers["stalkchain"]
    if len(servers) != 1 or server["type"] != "streamable-http" or server["url"] != ORIGIN + "/mcp/directory":
        raise ValueError("Only the StalkChain directory connector belongs in this ZIP")
    if server.get("headers") or server["extensions"]["com.openai"]["auth"] != {
        "type": "oauth", "client": {"mode": "dcr"}, "baseScopes": ["mcp"],
        "authorizationUrl": ORIGIN + "/oauth/authorize",
        "tokenUrl": ORIGIN + "/oauth/token",
        "registrationUrl": ORIGIN + "/oauth/register",
    }:
        raise ValueError("Expected public OAuth settings for dynamic registration")
    ui = metadata["interface"]
    for field in ("websiteURL", "supportURL", "privacyPolicyURL", "termsOfServiceURL"):
        if not ui[field].startswith("https://"):
            raise ValueError(field)
    for field in ("displayName", "shortDescription"):
        if not 1 <= len(ui[field]) <= 30:
            raise ValueError(field)
    for field in ("logo", "composerIcon"):
        if not files[ui[field].removeprefix("./")].startswith(b"\x89PNG\r\n\x1a\n"):
            raise ValueError(field)
    cases = metadata["review"]["test_cases"]
    for kind, count in (("positive", 5), ("negative", 3)):
        fields = ["description", "prompt", "expected_behavior"]
        if kind == "positive":
            fields.append("tools_triggered")
        if len(cases[kind]) != count or any(not case[f].strip() for case in cases[kind] for f in fields):
            raise ValueError(f"Incomplete {kind} review cases")


def build():
    paths = ["plugin.json", "mcp.json", "assets/icon.png", "assets/logo.png", "LICENSE"]
    paths.extend(f"skills/{name}/SKILL.md" for name in SKILLS)
    files = {path: (ROOT / path).read_bytes() for path in paths}
    # OpenAI requires per-server extensions that the generic 1.0 MCP schema rejects.
    portable = json.loads(files["mcp.json"])
    files["mcp.json"] = (ROOT / "chatgpt/mcp.json").read_bytes()
    validate(files)
    base = json.loads(files["mcp.json"])
    del base["mcpServers"]["stalkchain"]["extensions"]
    if base != portable:
        raise ValueError("OpenAI and portable server definitions differ")
    archive = ROOT / "dist/stalkchain-chatgpt.zip"
    archive.parent.mkdir(exist_ok=True)
    with ZipFile(archive, "w") as out:
        for path, content in files.items():
            out.writestr(ZipInfo(path), content, compress_type=ZIP_DEFLATED)
    print(f"{archive} ({len(files)} files)")


if __name__ == "__main__":
    build()
