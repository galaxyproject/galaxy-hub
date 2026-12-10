---
subsites:
- all
title: "OMERO/Galaxy data import – Latest updates"
date: "2026-12-09"
tease: "Latest updates on importing data from OMERO into Galaxy"
hide_tease: false
tags: 
    - imaging
    - nfdi
    - tools
    - new feature
contributions:
  authorship:
    - rmassei
    - davelopez
  funding:
    - nfdi4bioimage
    - helmholtz-ufz
---

[OMERO](https://www.openmicroscopy.org/omero/) is a widely adopted open-source platform for managing, visualizing and sharing microscopy data. It stores images alongside their metadata and user-defined annotations, supports 165 imaging formats via Bio-Formats (as of 9 December 2026) and offers a user-friendly interface.
A suite of Galaxy tools and features allows users to fetch images and data from OMERO and transfer them directly to Galaxy for further image processing. Once analyzed, results can be sent back to OMERO. This round trip enables users to carry out their entire analysis in Galaxy and to analyze data stored in OMERO using FAIR pipelines.

**Update to the Download IDR/OMERO Tool**

In recent months, we have updated the [Download IDR/OMERO tool](https://usegalaxy.eu/?tool_id=toolshed.g2.bx.psu.edu/repos/iuc/idr_download_by_ids/idr_download_by_ids/0.50) to v0.5, which introduces several new features. The update reflects recent developments in bioimaging as well as new security features in Galaxy, and brings the Download IDR/OMERO tool in line with the rest of the OMERO suite, a set of Galaxy tools for interacting with OMERO. The suite includes:

The OMERO suite includes:

- **Import data from Galaxy into OMERO:** [OMERO Image Import](https://usegalaxy.eu/?tool_id=toolshed.g2.bx.psu.edu/repos/ufz/omero_import/omero_import) and [OMERO Metadata Import](https://usegalaxy.eu/?tool_id=toolshed.g2.bx.psu.edu/repos/ufz/omero_metadata_import/omero_metadata_import)
- **Get object IDs:** [OMERO IDs](https://usegalaxy.eu/?tool_id=toolshed.g2.bx.psu.edu/repos/ufz/omero_filter/omero_filter) and [OMERO get IDs](https://usegalaxy.eu/?tool_id=toolshed.g2.bx.psu.edu/repos/ufz/omero_get_id/omero_get_id)
- **Get tables and key-value pairs:** [OMERO get Object](https://usegalaxy.eu/?tool_id=toolshed.g2.bx.psu.edu/repos/ufz/omero_get_value/omero_get_value)
- **Import ROIs and convert Datasets to Plates:** [OMERO ROI Import](https://usegalaxy.eu/?tool_id=toolshed.g2.bx.psu.edu/repos/ufz/omero_roi_import/omero_roi_import) and [OMERO Dataset to Plate](https://usegalaxy.eu/?tool_id=toolshed.g2.bx.psu.edu/repos/ufz/omero_dataset_to_plate/omero_dataset_to_plate)
- Get Object IDs
- Get Table and key-value pairs
- Import ROIs and create Datasets in OMERO

A hands-on tutorial for the suite is available on the [Galaxy Training Network](https://training.galaxyproject.org/training-material/topics/imaging/tutorials/omero-suite/tutorial.html).

Now, let’s examine the new features of the Download IDR/OMERO tool.

**Credential Input, Vault System, and UUID Session Key**

[A brand-new feature](https://archive.galaxyproject.org/news/2026-01-12-tool-credentials-system/) that gives the possibility to input user credentials using the powerful credential management system implemented in Galaxy 25.1, which enables tools to securely access external APIs and services through encrypted secret storage.

![Galaxy-OMERO-credentials](credentials_omero_galaxy.png)

This system allows users to enter multiple credentials and, consequently, connect to several OMERO instances within a single run. 
Moreover, the tool also supports [UUID session keys](https://omero.readthedocs.io/en/stable/users/cli/sessions.html#multiple-sessions), which can be obtained via the OMERO Python API or directly through OMERO.web. The tool also offers the option to terminate the session once the job has been executed successfully, increasing security.

**Import more data from IDR with OME-Zarr support**
[OME-Zarr](https://ngff.openmicroscopy.org/index.html) is a a cloud-friendly, AI-ready, community-driven open format for bioimaging data. Several dataset in IDR (and as well BioImage Archive) are currently been converted to Zarr. For Zarr images stored in IDR, the tool provides links to their S3/HTTPS storage locations, together with an interactive link for NGFF validation in Galaxy. In this way, OME-Zarr can be directly visualize in Galaxy in DataViz tools like Neuroglancer, Vizarr or Vol-E.

![Galaxy-omezarr](galaxy-omero-zarr.gif)
Furthermore, it is possible now to download from IDR:

- **Images:** Enter a single image ID, or a space-separated list of image IDs. If there are more than 20 images dataset associated with a specific Image ID, the tool will create a TSV file with all download links.
- **Key-Value pairs annotation:** Choose the object type (Image, Project, Screen or Well) and enter its ID. All key-value pairs (map annotations) attached to that object are saved as a TSV file with the columns namespace, key and value.
- **Tables:** Enter a Screen ID. The bulk_annotations table (OMERO.table) attached to that screen is saved as a TSV file.



**Import original files or export as TIFF from a private OMERO instance**
Images can be selected by image ID or by OMERO dataset ID. If a dataset ID is selected, all images in that dataset are downloaded.

Then choose what to download:

- **Plane:** Downloads a single plane defined by the channel index, z-plane, and time point (all indices start at 0). The output is a 2D image (YX).
- **Stack:** Downloads all z-planes for a single channel and time point as a TIFF file. The output is a 3D image (ZYX). The download can be limited to a tile specified as x,y,width,height in pixels, where x,y is the upper-left corner.
- **Hypercube:** Downloads all dimensions as a TIFF file. The output is a 5D image (ZCTYX).
- **Original:** Downloads the files exactly as originally uploaded to OMERO, rather than converting them. 

**What's next?**

At present, the tool does not support import from Screen/Plate, an important feature for High Content Screening experiments. As next step, it would be great to implement import from these OMERO Object and further cover user needs.

**Not enough?**
There are still some option to bring data from OMERO to Galaxy:

- Connect OMERO directly as a file source to fetch images from a target OMERO instance! 
Upload images from OMERO to Galaxy using the OMERO plugin [OMERO.openlink](https://github.com/sukunis/OMERO.openlink)! The plugin generates download links for selected images, which can be pasted directly into the Galaxy Upload tool.

