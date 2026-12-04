# rivertools

An example of a small Python package that holds functions you want to reuse in many projects. See [module 06](../python-files.md) for how to install it into another project.

```
rivertools/
├── pyproject.toml          # name, version, and dependencies of the package
├── README.md
└── src/
    └── rivertools/         # the package itself (the name you import)
        ├── __init__.py     # makes the folder a package; sets what `import rivertools` gives you
        ├── hydraulics.py
        └── units.py
```

Use it from another uv project:

```bash
uv add --editable ../path/to/rivertools
```

```python
import rivertools as rt
rt.manning_velocity(2.0, 0.0005)
rt.units.cfs_to_cms(1000)
```
