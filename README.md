# SemVer Order

Compare strict Semantic Versioning 2.0.0 versions for release automation without third-party packages.

    python semver.py 1.0.0-rc.2 1.0.0
    # -1
    python -m unittest -v

    from semver import compare
    assert compare("1.0.0-beta.2", "1.0.0-beta.11") == -1

Returns -1, 0, or 1 according to precedence. Numeric core and prerelease identifiers compare numerically; nonnumeric prereleases are ordered in ASCII; builds are validated but ignored for precedence. Invalid formats raise ValueError (CLI exits 2). This intentionally does not support version constraints or non-SemVer formats such as v prefixes, PEP 440, or missing patch components.

Specification: https://semver.org/

Python 3.10+. MIT licensed.
