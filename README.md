# IdentifProj

This repository contains a modified version of the QGIS plugin `IdentifProj`.

## Origin

This work is derived from the original `IdentifProj` plugin, version `0.5.1`.

Original authors listed in the plugin metadata:

- Leonie Leroux
- Jacques Beilin
- ENSG-Geomatique

## License and reuse

The original plugin states that it is distributed under `open licence 2.0`.

This repository republishes and uses that original work on the same stated basis, and includes local modifications made to improve compatibility and maintenance.

## Local modifications

Changes made in this repository include:

- Qt6 / QGIS 4 compatibility updates
- plugin metadata updates for QGIS 4
- packaging and documentation adjustments

## Notes

For local installation in QGIS, the plugin directory name should be `IdentifProj`.
Do not install it under a directory name containing version numbers or hyphens such as `IdentifProj-0.5.1`, because QGIS loads plugins as Python packages.
