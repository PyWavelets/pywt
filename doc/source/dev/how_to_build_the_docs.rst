.. _dev-building-docs:

How to build the docs locally
=============================

Install the build tools, Spin and documentation dependencies from the
repository root using pip 25.1 or later::

    python -m pip install --group build --group dev-cli --group doc

Then tell Spin to build the Sphinx documentation::

    spin docs

Then open a webserver to serve the built HTML files::

    python -m http.server -d doc/build/html 8000

And open your local docs in a web browser by visiting http://localhost:8000/.

If it's your first time building the docs, it will take a while but should go
faster on subsequent re-builds.
