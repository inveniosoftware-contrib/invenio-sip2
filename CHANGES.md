# Changes

<!-- version list -->

## Version 2.0.0 (released 2026-12-17)

Major change:

* Requires Python 3.14.

Minor changes:

* Upgrades dependencies.
* Skip unknown SIP2 fields instead of stopping the server.

## Version 1.0.1 (released 2026-09-07)

Minor changes:

* Upgrades dependencies.
* Mask passwords in request logs.
* Accept SIP2 checksums summed over code points.

## Version 1.0.0 (released 2026-05-04)

Major change:

* Migrates from Poetry to uv as package manager.
* Replaces isort, pydocstyle and pytest-black-ng with ruff for linting and formatting.
* Adds pip-audit for vulnerability checking in the CI pipeline.
* Adds poethepoet for task management.
* Updates CI workflow to use uv and support Python 3.10–3.14.
* Migrates documentation files from reStructuredText to Markdown format.
* Removes unused Sphinx documentation build and related files.
* Moves pytest configuration from pytest.ini into pyproject.toml.
* Switches build backend from poetry-core to setuptools.
* Updates all dependencies to their latest versions and removes upper bounds.

## Version 0.6.26 (released 2025-10-31)

Minor change:

* Adds decorator to inject language from the current patron session or client.
* Sends the language to action handler when if possible.
* Bumps dependencies.

## Version 0.6.25 (released 2025-06-02)

Minor change:

* Bumps dependencies.
* Allows python versions 3.9.2 - 3.12.
* Unrestricts sqlalchemy-utils.

## Version 0.6.24 (released 2025-02-21)

Minor change:

* Updates dependencies.
* Allows python versions 3.9 - 3.12

## Version 0.6.23 (released 2024-05-08)

Minor change:

* Updates dependencies.
* Adds `docker-services` parameter to `run-tests` to allow starting of necessary services for test.

## Version 0.6.22 (released 2023-11-24)

Minor change:

* Updates dependencies.
* Updates poetry version in workflow for github actions.

## Version 0.6.21 (released 2023-06-15)

Minor change:

* Uses warning instead error to log parse circulation error.
* Updates dependencies.

## Version 0.6.20 (released 2023-03-30)

Minor change:

* Uses invenio_i18n instead flask_babelex.
* Updates dependencies.

## Version 0.6.19 (released 2022-12-19)

**Bug fix:**

* Fixes patron information summary field.

## Version 0.6.18 (released 2022-12-16)

**Implemented enhancements:**

* Implements fee paid action.

**Bug fix:**

* Fixes readthedoc compilation.

**Minor change:**

* Adds more documentation.

## Version 0.6.17 (released 2022-11-07)

**Minor change:**

* Uses http method on monitoring api blueprint.
* Updates Flask dependency.

## Version 0.6.16 (released 2022-08-31)

**Bug fix:**

* Fixes project dependency.

## Version 0.6.15 (released 2022-08-30)

**Bug fix:**

* Fixes sphinx dependency.

## Version 0.6.14 (released 2022-08-30)

**Bug fix:**

* Fixes datastore local proxy.

**Minor change:**

* Changes logging level for `CommandNotFound` and `UnicodeDecodeError`.
* Moves to poetry.

## Version 0.6.13 (released 2021-08-25)

**Bug fix:**

* Fixes request resend wrong decoding.

**Minor change:**

* Adds CommandNotFound exception.
* Catchs all exceptions when reading the request.

## Version 0.6.12 (released 2021-08-24)

**Bug fix:**

* Fix missing parsing date.
* Fix request resend checksum validation.

**Minor change:**

* Adds module version in logging formatter.

## Version 0.6.11 (released 2021-08-17)

**Bug fix:**

* Forces text encoding on checksum generation

## Version 0.6.10 (released 2021-08-09)

**Minor change:**

* Improves server logging.
* Ensures that the sequence number is present in the message if the selfchek terminal sends it.
* Adds sequence number and checksum in dumped message.
* Adds cached property to extension.

**Bug fix:**

* Fixes circulation date parsing.
* Rewrites error detection for request and response message.

## Version 0.6.9 (released 2021-07-28)

**Bug fix:**

* Fixes invenio-search version.
* Fixes invenio-db version.

## Version 0.6.8 (released 2021-07-27)

**Minor change:**

* Catches runtime error.
* Uses pydocstyle and pycodestyle.
* Increase code coverage.
* Cleans code.

## Version 0.6.7 (released 2021-07-19)

**Bug fix:**

* Fixes missing conversion of i18n language.
* Fixes date format.

## Version 0.6.6 (released 2021-07-14)

**Minor changes:**

* Defines supported messages from handlers config.

**Bug fix:**

* Fixes empty patron session.
* Improves i18n language.

## Version 0.6.5 (released 2021-07-12)

**Minor changes:**

* Logs more information for debugging

## Version 0.6.4 (released 2021-06-30)

**Bug fix:**

* Fixes wrong circulation messages response.
* Fixes no such process in command line utilities.

## Version 0.6.3 (released 2021-06-15)

**Bug fix:**

* Fixes error on renew action.

## Version 0.6.2 (released 2021-06-14)

**Minor changes:**

* implement summary for patron information.
* Fixes fixed field wrong length.

## Version 0.6.1 (released 2021-06-14)

**Minor changes:**

- Use invenio-sip2 logger for server error logs.

## Version 0.6.0 (released 2021-06-11)

**Implemented enhancements:**

- Implements request resend action.
- Adds CLI to stop the server.
- Implements sequence number error detection.

## Version 0.5.1 (released 2021-05-06)

**Minor changes:**

- Increase code coverage.
- Updates documentation.
- Cleans and rewrites code.

## Version 0.5.0 (released 2021-03-25)

**Implemented enhancements:**

- Adds datastore to save clients and servers state.
- Adds record metadata management.
- Adds APIs to monitor servers and clients.
- Implements specific logger to log selfcheck requests and server responses.

## Version 0.4.0 (released 2020-11-26)

**Implemented enhancements:**

- Implements Patron status action.
- Moves to github action for continuous Integration.

**Fixed bugs:**

- Increase code coverage

## Version 0.3.0 (released 2020-10-13)

**Implemented enhancements:**

- Adds Item information action.
- Implements circulation actions
- Adds base of patron session.
- Uses pycountry for language management.

**Fixed bugs:**

- Missing line terminator to tell to client that all bytes are sent.

## Version 0.2.0 (released 2020-08-10)

**Implemented enhancements:**

- Implements Patron information action.
- Adds Remote ILS handlers configuration.

## Version 0.1.0 (released 2020-05-25)

- Base of automated circulation system.
