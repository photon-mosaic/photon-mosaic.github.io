# <img src="_static/logo.png" alt="photon-mosaic logo" width="36" style="vertical-align: middle; margin-right:8px"> Mosaics

The Mosaics are a set of open-source packages for analysing optical neural recordings, from multiphoton imaging to fiber photometry. They are developed together by the [Neuroinformatics Unit](https://neuroinformatics.dev/), the [Allen Institute for Neural Dynamics](https://alleninstitute.org/division/neural-dynamics/) and the [International Brain Laboratory](https://www.internationalbrainlab.com/).

<img src="_static/general_schematic.png" alt="photon-mosaic overview schematic">

We are currently working on three repositories:

- [`photon-mosaic`](https://api.photon-mosaic.org): a modular, extensible Python API package that handles all the steps required for multiphoton imaging, from image processing to signal processing, up to the extraction of DF/F and spikes. We aim to be inclusive of different algorithms at every step of the analysis and to ensure interoperability between tools built by different researchers. We also aim to provide tutorials, documentation, and high test coverage in order to guarantee reproducibility and standardisation, and to keep the analysis optimised from a memory-consumption perspective. Our architectural foundations are inspired by [SpikeInterface](https://spikeinterface.readthedocs.io/).

- [`photon-mosaic-pipeline`](https://pipeline.photon-mosaic.org): a workflow package, based on [Snakemake](https://snakemake.readthedocs.io/), that automates analysis steps on HPC systems, leverages GPUs, and standardises outputs using the [NeuroBlueprint](https://neuroblueprint.neuroinformatics.dev/) format. It currently depends only on external packages, but we plan to integrate it with the `photon-mosaic` library in the future.

- [`fiber-mosaic`](https://github.com/photon-mosaic/fiber-mosaic): a Python package for loading and processing fiber photometry data. It reads recordings from Tucker-Davis Technologies, Doric, Neurophotometrics, CSV and NWB files, and can stream NWB files directly from the [DANDI Archive](https://dandiarchive.org/). Recordings from different illumination wavelengths (for example the signal and the isosbestic control) are kept together as a group that shares the same fibers. Processing steps include filtering, isosbestic correction, baseline correction and DF/F, and they are computed only when the data is read, so a chain of steps can be saved and reloaded. Like `photon-mosaic`, it is built on [SpikeInterface](https://spikeinterface.readthedocs.io/). The package is at an early stage of development.

We hold an open development meeting every two weeks on **Wednesdays at 4:00 pm (UK time)**, on [Microsoft Teams](https://teams.microsoft.com/meet/394516365050292?p=sf1YrtsPkGHzLUoCXG). Everyone is welcome. Meeting notes are posted in our [Zulip channel](https://neuroinformatics.zulipchat.com/#narrow/channel/500681-photon-mosaic).

```{raw} html
<p id="meeting-next"></p>
```

Please check our [Zulip channel](https://neuroinformatics.zulipchat.com/#narrow/channel/500681-photon-mosaic) for possible scheduling changes, for example around holiday periods.
