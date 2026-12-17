# Contributing

Contributions are welcome, and they are greatly appreciated! Every
little bit helps, and credit will always be given.

## Types of Contributions

### Report Bugs

Report bugs at https://github.com/inveniosoftware-contrib/invenio-sip2/issues.

If you are reporting a bug, please include:

* Your operating system name and version.
* Any details about your local setup that might be helpful in troubleshooting.
* Detailed steps to reproduce the bug.

### Fix Bugs

Look through the GitHub issues for bugs. Anything tagged with "bug"
is open to whoever wants to implement it.

### Implement Features

Look through the GitHub issues for features. Anything tagged with "feature"
is open to whoever wants to implement it.

### Write Documentation

Invenio-SIP2 could always use more documentation, whether as part of the
official Invenio-SIP2 docs, in docstrings, or even on the web in blog posts,
articles, and such.

### Submit Feedback

The best way to send feedback is to file an issue at
https://github.com/inveniosoftware-contrib/invenio-sip2/issues.

If you are proposing a feature:

* Explain in detail how it would work.
* Keep the scope as narrow as possible, to make it easier to implement.
* Remember that this is a volunteer-driven project, and that contributions
  are welcome :)

## Get Started!

Ready to contribute? Here's how to set up `invenio-sip2` for local development.

1. Fork the `inveniosoftware-contrib/invenio-sip2` repo on GitHub.
2. Clone your fork locally:

   ```console
   git clone git@github.com:your_name_here/invenio-sip2.git
   ```

3. Install your local copy into a virtualenv. Assuming you have
   virtualenvwrapper installed, this is how you set up your fork for local
   development:

   ```console
   mkvirtualenv invenio-sip2
   cd invenio-sip2/
   pip install -e .[all]
   ```

4. Create a branch for local development:

   ```console
   git checkout -b name-of-your-bugfix-or-feature
   ```

   Now you can make your changes locally.

5. When you're done making changes, check that your changes pass tests:

   ```console
   ./run-tests.sh
   ```

   The tests will provide you with test coverage and also check PEP8
   (code style), PEP257 (documentation), flake8 as well as build the Sphinx
   documentation and run doctests.

6. Commit your changes and push your branch to GitHub. Write the commit
   messages as [Conventional Commits](https://www.conventionalcommits.org/):
   they decide the next version number and the changelog (see
   [Releasing](#releasing)).

   ```console
   git add .
   git commit -s -m "fix(server): skip unknown SIP2 fields"
   git push origin name-of-your-bugfix-or-feature
   ```

   `feat` raises the minor version; `fix`, `perf`, `build`, `ci`, `chore`,
   `docs`, `style`, `refactor` and `test` raise the patch version. A `!`
   after the type (`feat!:`) or a `BREAKING CHANGE:` footer marks a breaking
   change.

7. Submit a pull request through the GitHub website.

## Pull Request Guidelines

Before you submit a pull request, check that it meets these guidelines:

1. The pull request should include tests and must not decrease test coverage.
2. If the pull request adds functionality, the docs should be updated. Put
   your new functionality into a function with a docstring.
3. The pull request should work for python 3.6 to 3.9. Check
   https://travis-ci.org/github/inveniosoftware-contrib/invenio-sip2/pull_requests
   and make sure that the tests pass for all supported Python versions.

## Releasing

Releases are cut by a maintainer with
[python-semantic-release](https://python-semantic-release.readthedocs.io/),
which reads the Conventional Commits since the last tag. Publishing the
GitHub Release triggers `.github/workflows/pypi-publish.yml`, which builds
the package and uploads it to PyPI through trusted publishing.

1. Merge the pull requests that go into the release, then update your local
   `master` from `inveniosoftware-contrib/invenio-sip2`. Run the next steps
   on `master`: the changelog links to the commits as they are there.

2. Print the next version number:

   ```console
   uv run poe version
   ```

3. Bump the version, the lock file and the changelog. This changes
   `pyproject.toml`, `invenio_sip2/version.py`, `uv.lock` and `CHANGES.md`,
   but does not commit, tag or push. Read `git diff --cached`, then open a
   pull request with the changes:

   ```console
   uv run poe release
   git diff --cached
   git switch -c release-vX.Y.Z
   git commit -m "chore(release): vX.Y.Z"
   git push origin release-vX.Y.Z
   ```

   Keep `chore(release): vX.Y.Z` as the title of the pull request: the
   changelog leaves out commits with that title.

   Do not run `semantic-release changelog` by hand: it adds duplicate
   sections for versions that `CHANGES.md` already lists.

4. Once the pull request is merged, update your local `master` and create
   the GitHub Release on it. Its notes are the new section of `CHANGES.md`:

   ```console
   awk '/^## /{n++} n==1' CHANGES.md > /tmp/notes.md
   gh release create vX.Y.Z --repo inveniosoftware-contrib/invenio-sip2 \
       --target master --title vX.Y.Z --notes-file /tmp/notes.md
   ```

5. Check that the "Publish" workflow succeeded and that the version is on
   https://pypi.org/project/invenio-sip2/.
