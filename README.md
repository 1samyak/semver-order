# SemVer Order

Compare release versions using Semantic Versioning precedence rather than ordinary string ordering. For example, rc.11 is newer than rc.2, and a final release is newer than any prerelease of the same major/minor/patch.

```sh
python semver.py 1.0.0-rc.2 1.0.0
# -1
python semver.py 1.0.0 1.0.0+build.9
# 0
```

```python
from semver import compare

assert compare("1.0.0-beta.2", "1.0.0-beta.11") == -1
```

Both the CLI and function return -1, 0 or 1 according to precedence (the CLI prints the number). Core and numeric prerelease identifiers compare numerically; nonnumeric prerelease identifiers compare by ASCII character order. Valid build metadata is ignored for precedence.

This follows the format and ordering defined by [Semantic Versioning 2.0.0](https://semver.org/), not PEP 440, version ranges, leading v prefixes or abbreviated versions. Invalid formats raise ValueError and the CLI exits 2. Any valid comparison, even -1, exits 0.

Python 3.10+ without third-party packages.

```sh
python -m unittest -v
```

MIT licensed.
