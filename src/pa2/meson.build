py.extension_module(
    'pa2',
    cythonize.process('__init__.py'),
    dependencies : py.dependency(),
    subdir : 'span',
    install : true,
)

# Type checkers cannot read the compiled extension; ship the pure-Python-mode source as its stub.
install_data(
    '__init__.py',
    rename : ['pa2.pyi'],
    install_dir : py.get_install_dir(pure : false) / 'span',
)
