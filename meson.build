project(
  'PyWavelets',
  'c', 'cython',
  version: run_command('util/version_utils.py', check: true).stdout().strip(),
  license: 'MIT',
  meson_version: '>= 1.4.0',
  default_options: [
    'buildtype=debugoptimized',
    'b_ndebug=if-release',
    'c_std=c17',
  ],
)

cython = find_program('cython', version: '>=3.2.5')

py = import('python').find_installation(pure: false)
py_dep = py.dependency()

subdir('pywt')
