#!/usr/bin/env python
"""Apply the adjoint (not the inverse) of a symmetric-boundary DWT.

The analysis map is a filter/decimation after a symmetric extension.
Its adjoint scatters filter contributions back through that extension,
ADDING contributions when reflected indices refer to the same sample.
See Folberth and Becker, Efficient Adjoint Computation for Wavelet and
Convolution Operators (2016), https://doi.org/10.1109/MSP.2016.2594277.

This example assumes mode='symmetric', a single wavelet on all axes,
and the original signal shape is known. It uses analysis filters, so
it also works for biorthogonal wavelets. No dense matrix is constructed.
"""
import numpy as np

import pywt


def dwt_adjoint_axis(a, d, wavelet, length, axis):
    """Transpose the one-axis analysis operator for the original length."""
    wavelet = pywt.Wavelet(wavelet) if isinstance(wavelet, str) else wavelet
    a = np.moveaxis(a, axis, 0)
    d = np.moveaxis(d, axis, 0)
    out = np.zeros(
        (length,) + a.shape[1:], dtype=np.result_type(a, d, np.float64)
    )

    # The kth analysis coefficient uses samples at 2*k+1-j,
    # with j the filter index. Symmetric padding folds this index
    # into [0, length-1] with period 2*length, including repeated edges.
    samples = 2 * np.arange(a.shape[0]) + 1
    for j, (lo, hi) in enumerate(zip(wavelet.dec_lo, wavelet.dec_hi)):
        i = (samples - j) % (2 * length)
        i = np.minimum(i, 2 * length - 1 - i)
        # np.add.at is essential: reflected indices can repeat.
        np.add.at(out, i, np.conjugate(lo) * a + np.conjugate(hi) * d)
    return np.moveaxis(out, 0, axis)


def wavedecn_adjoint(coeffs, shape, wavelet):
    """Transpose wavedecn with symmetric boundaries and all axes transformed."""
    wavelet = pywt.Wavelet(wavelet) if isinstance(wavelet, str) else wavelet
    # Odd and even input lengths may produce the same coefficient length.
    # Track the original shape at each level rather than guessing from coeffs.
    shapes = [tuple(shape)]
    for _ in coeffs[1:]:
        shapes.append(tuple(
            pywt.dwt_coeff_len(n, wavelet.dec_len, 'symmetric')
            for n in shapes[-1]
        ))

    ndim = len(shape)
    approx = coeffs[0]
    for details, original_shape in zip(coeffs[1:], reversed(shapes[:-1])):
        bands = {**details, 'a' * ndim: approx}
        # Forward dwtn applies separable filters in axis order.
        # Transpose the product by applying the transposes in reverse order.
        for axis in reversed(range(ndim)):
            bands = {
                key[:-1]: dwt_adjoint_axis(
                    value, bands[key[:-1] + 'd'], wavelet, original_shape[axis], axis
                )
                for key, value in bands.items()
                if key.endswith('a')
            }
        approx = bands['']
    return approx


if __name__ == '__main__':
    rng = np.random.default_rng(42)
    x = rng.standard_normal((127, 130))
    wavelet = 'db4'
    coeffs = pywt.wavedecn(x, wavelet, mode='symmetric', level=3)
    flat, slices, shapes = pywt.ravel_coeffs(coeffs)
    y = rng.standard_normal(flat.shape)
    y_coeffs = pywt.unravel_coeffs(y, slices, shapes, output_format='wavedecn')

    transpose = wavedecn_adjoint(y_coeffs, x.shape, wavelet)
    inverse = pywt.waverecn(y_coeffs, wavelet, mode='symmetric')[:x.shape[0], :x.shape[1]]
    lhs = np.vdot(flat, y)
    rhs = np.vdot(x, transpose)
    print('Adjoint inner-product error:', abs(lhs - rhs))
    print('Inverse inner-product error:', abs(lhs - np.vdot(x, inverse)))
    np.testing.assert_allclose(lhs, rhs, rtol=1e-12, atol=1e-12)
