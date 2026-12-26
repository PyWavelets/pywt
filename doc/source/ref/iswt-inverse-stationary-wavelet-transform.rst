.. _ref-iswt:

.. currentmodule:: pywt

Inverse Stationary Wavelet Transform
------------------------------------

Inverse :ref:`stationary wavelet transforms <ref-swt>` are provided.

**Note**: These inverse transforms are not yet optimized for speed.  Only, the
n-dimensional inverse transform currently has ``axes`` support.

Multilevel 1D ``iswt``
~~~~~~~~~~~~~~~~~~~~~~

.. autofunction:: iswt

With the default ``trim_approx=False``, :func:`swt` returns one
``(cA, cD)`` pair per level. If you stack these pairs into a NumPy array,
restore the pairs before passing the coefficients to :func:`iswt`. The
stacked array can have the same shape as trimmed coefficients from a
multidimensional signal.

>>> import numpy as np
>>> import pywt
>>> x = np.arange(1., 9.)
>>> stacked = np.asarray(pywt.swt(x, 'haar', level=2))
>>> pairs = [tuple(level) for level in stacked]
>>> np.testing.assert_allclose(pywt.iswt(pairs, 'haar'), x)

Multilevel 2D ``iswt2``
~~~~~~~~~~~~~~~~~~~~~~~

.. autofunction:: iswt2

Multilevel n-dimensional ``iswtn``
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. autofunction:: iswtn
