"""Collect public stable releases without exposing GitHub credentials to visitors."""
import json
import re
import subprocess
from pathlib import Path

OWNER = "Alec-Vitalievich"
OUTPUT = Path(__file__).resolve().parents[1] / "docs/_data/releases.json"
QUERY = """
query($endCursor: String) {
  user(login: "Alec-Vitalievich") {
    repositories(first: 50, after: $endCursor, privacy: PUBLIC,
                 ownerAffiliations: [OWNER], isFork: false) {
      pageInfo { hasNextPage endCursor }
      nodes {
        name description isPrivate isFork isArchived
        latestRelease {
          tagName publishedAt isDraft isPrerelease
          releaseAssets(first: 30) { nodes { name } }
        }
      }
    }
  }
}
"""


def collect(repos):
    items = []
    for repo in repos:
        release = repo["latestRelease"]
        if (repo["isPrivate"] or repo["isFork"] or repo["isArchived"]
                or not release or release["isDraft"] or release["isPrerelease"]
                or not release["publishedAt"]):
            continue
        slug = repo["name"]
        if not re.fullmatch(r"[A-Za-z0-9_.-]+", slug) or slug in {".", ".."}:
            raise ValueError("Invalid repository name")
        files = [asset["name"].lower() for asset in release["releaseAssets"]["nodes"]]
        platforms = [label for suffix, label in [
            ((".ipa",), "iOS"), ((".dmg", ".pkg", "-mac.zip"), "macOS"),
            ((".exe", ".msi"), "Windows"), ((".apk",), "Android"),
            ((".deb", ".rpm", ".appimage"), "Linux")]
            if any(f.endswith(suffix) for f in files)]
        items.append({
            "slug": slug,
            "name": re.sub(r"[-_]+", " ", slug).strip() or slug,
            "tag": release["tagName"],
            "date": release["publishedAt"][:10],
            "text": repo["description"] or "Explore the latest release, downloads and project documentation on GitHub.",
            "devices": " / ".join(platforms) or "Software",
        })
    return sorted(items, key=lambda app: app["slug"].lower())


def main():
    pages = json.loads(subprocess.check_output([
        "gh", "api", "graphql", "--paginate", "--slurp", "-f", "query=" + QUERY
    ]))
    if not pages or any(page.get("errors") for page in pages):
        raise RuntimeError("Incomplete GitHub response")
    items = collect(repo for page in pages for repo in page["data"]["user"]["repositories"]["nodes"])
    if not items:
        raise RuntimeError("Empty catalog, keeping last good data")
    print("Public releases:", ", ".join(a["slug"]+" "+a["tag"] for a in items))
    OUTPUT.write_text(json.dumps(items, indent=2, ensure_ascii=False)+"\n", encoding="utf-8")


if __name__ == "__main__":
    main()
