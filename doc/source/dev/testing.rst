.. _dev-testing:

Testing
=======

Continuous integration with GitHub Actions
------------------------------------------

The project is using GitHub Actions for continuous integration and testing.

Current build status is:

.. image:: https://github.com/PyWavelets/pywt/actions/workflows/tests.yml/badge.svg?branch=main
    :alt: Build Status
    :target: https://github.com/PyWavelets/pywt/actions/workflows/tests.yml?query=branch%3Amain

If you are submitting a patch or pull request please make sure it
does not break the build.


Running tests locally
---------------------

To build and test a checkout with a specific Python version, run these
commands from the repository root. Replace ``3.12`` with the version you
want to test.

.. code-block:: bash

    uv venv --python 3.12
    source .venv/bin/activate
    uv pip install --group test .
    cd demo
    python -m pytest --pyargs pywt -v

On Windows, activate the environment with ``.venv\Scripts\Activate.ps1``
in PowerShell. Running `pytest`_ from ``demo`` ensures Python imports the
installed package.

To check the documentation examples from the same directory, run:

.. code-block:: bash

    python ../pywt/tests/test_doc.py

.. _pytest: https://pytest.org
