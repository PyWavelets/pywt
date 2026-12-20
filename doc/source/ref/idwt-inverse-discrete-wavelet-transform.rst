.. _ref-idwt:

.. currentmodule:: pywt

=========================================
Inverse Discrete Wavelet Transform (IDWT)
=========================================


Single level ``idwt``
---------------------

.. autofunction:: idwt


Multilevel reconstruction using ``waverec``
-------------------------------------------

.. autofunction:: waverec


Direct reconstruction with ``upcoef``
-------------------------------------

.. autofunction:: upcoef

For a multilevel decomposition, ``take=len(x)`` selects the central samples
after the final reconstruction step. In contrast, :func:`waverec` uses the
detail coefficient lengths to align the approximation at each level.
Consequently, components reconstructed separately with :func:`upcoef`
can have the right length but be shifted relative to one another.

To reconstruct one component from :func:`wavedec` coefficients, replace
the other arrays with zeros of matching shape and dtype and use
:func:`waverec` with the original wavelet and extension mode. If the original
1D signal ``x`` has odd length, :func:`waverec` can return one extra sample
at the end. Keep the first ``len(x)`` samples with ``result[:len(x)]``.

Starting from the signal, :func:`mra` with ``transform='dwt'`` returns all
aligned components and trims them to the original length automatically:

>>> import numpy as np
>>> import pywt
>>> x = np.arange(15.)
>>> cA2, cD2, cD1 = pywt.wavedec(x, 'db2', mode='reflect', level=2)
>>> coeffs = [cA2, np.zeros_like(cD2), np.zeros_like(cD1)]
>>> result = pywt.waverec(coeffs, 'db2', mode='reflect')
>>> a2, d2, d1 = pywt.mra(x, 'db2', level=2, transform='dwt', mode='reflect')
>>> len(result), len(a2)
(16, 15)
>>> np.testing.assert_allclose(result[:len(x)], a2, atol=1e-12)
>>> np.testing.assert_allclose(a2 + d2 + d1, x, atol=1e-12)
