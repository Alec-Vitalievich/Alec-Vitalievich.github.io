from catalog import collect

release = dict(tagName="v1", publishedAt="2026-12-20T12:00:00Z", isDraft=False,
               isPrerelease=False, releaseAssets={"nodes":[{"name":"Example.ipa"}]})
repo = dict(name="New-App", description="Example", isPrivate=False, isFork=False,
            isArchived=False, latestRelease=release)
items = collect([repo])
assert len(items) == 1 and items[0]["name"] == "New App" and items[0]["devices"] == "iOS"
assert collect([dict(repo, latestRelease=dict(release, tagName="v2"))])[0]["tag"] == "v2"
assert not collect([dict(repo, latestRelease=None)])
for flag in ("isPrivate", "isFork", "isArchived"):
    assert not collect([{**repo, flag:True}])
for flag in ("isDraft", "isPrerelease"):
    assert not collect([dict(repo, latestRelease={**release,flag:True})])
print("Catalog discovery, updates and exclusions passed.")
