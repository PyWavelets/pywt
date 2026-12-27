#!/usr/bin/env python

import numpy as np
from numpy.testing import assert_allclose, assert_almost_equal, assert_array_equal

import pywt


def test_centrfreq():
    # db1 is Haar function, frequency=1
    w = pywt.Wavelet('db1')
    expected = 1
    result = pywt.central_frequency(w, precision=12)
    assert_almost_equal(result, expected, decimal=3)
    # db2, frequency=2/3
    w = pywt.Wavelet('db2')
    expected = 2/3.
    result = pywt.central_frequency(w, precision=12)
    assert_almost_equal(result, expected)


def test_scal2frq_scale():
    scale = 2
    w = pywt.Wavelet('db1')
    expected = 1. / scale
    result = pywt.scale2frequency(w, scale, precision=12)
    assert_almost_equal(result, expected, decimal=3)

def test_frq2scal_freq():
    freq = 2
    w = pywt.Wavelet('db1')
    expected = 1. / freq
    result = pywt.frequency2scale(w, freq, precision=12)
    assert_almost_equal(result, expected, decimal=3)


def test_intwave_orthogonal():
    w = pywt.Wavelet('db1')
    int_psi, x = pywt.integrate_wavelet(w, precision=12)
    ix = x < 0.5
    # For x < 0.5, the integral is equal to x
    assert_allclose(int_psi[ix], x[ix])
    # For x > 0.5, the integral is equal to (1 - x)
    # Ignore last point here, there x > 1 and something goes wrong
    assert_allclose(int_psi[~ix][:-1], 1 - x[~ix][:-1], atol=1e-10)


def test_qmf_unsigned():
    filt = np.array([1, 2, 255, 4], dtype=np.uint8)
    assert_array_equal(pywt.qmf(filt), [4, -255, 2, -1])
    assert_array_equal(filt, [1, 2, 255, 4])

    # No signed NumPy integer can hold all uint64 coefficients.
    high = np.array([2**63 + 1, 1], dtype=np.uint64)
    result = pywt.qmf(high)
    assert result.dtype == np.float64
    assert result[1] == -float(high[0])
