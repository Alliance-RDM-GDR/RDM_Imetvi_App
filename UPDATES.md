# IMetVi — Updates

Human-readable changelog. Entries are grouped by development session and
listed newest first. For how the pieces fit together, see
[`ARCHITECTURE.md`](ARCHITECTURE.md).

---

## 2026-11-30 — Links to the standards

- New **Standards** button (toolbar): lists every standard the app knows,
  with links to its official reference, the current context first. The
  Recommended Fields tab also opens with a *Reference standard* line, and
  the Curation and Recommended tabs now follow links (they were
  `QTextEdit`s, which draw links without opening them).
- Registry entries may carry `extra_links` (label, URL; translated in
  `standards_fr.py`): ESRI Shapefile description (Vector GIS), EMPIAR
  (Cryo-EM), BIDS extension list (Eye Tracking), REMBI guidance
  (OME-Zarr).
- Every URL in the registry was checked. Five were dead and were replaced:
  REMBI guidance (BioImage Archive), BIDS microscopy specification, the
  BEP020 page (eye tracking now points at the BIDS physiological and
  other continuous recordings specification), the Leica LIF page
  (Bio-Formats notes) and the ASPRS LAS page (OGC LAS standard).
  `iso.org` and `cipa.jp` refuse automated requests but are valid.
- **Standards audit, context by context** (names, links and "not covered"
  text checked against the official documents):
  - *Eye Tracking*: eye tracking is now part of BIDS (physiological
    recordings, `PhysioType` `eyetrack`; stable release 1.11.2), so the
    "BEP020 is still a proposal" claim and the `_eyetrack.tsv.gz` file name
    were wrong. Fixed in the registry (EN/FR), ARCHITECTURE and README.
    The field names the app uses match the final specification.
  - *NetCDF*: the entry said "ISO 19115 via CF", but CF does not map to
    ISO 19115; ACDD does. It now names CF with ACDD discovery attributes,
    and keeps ISO 19115 as a link.
  - *HDF5*: now described as a generic container with no metadata standard
    of its own; CF and NeXus added as the conventions that apply.
  - *OME-Zarr*: names NGFF 0.4 and 0.5 (the parser already reads both) and
    drops the outdated "BEP031" (BIDS Microscopy is part of the
    specification).
  - *GeoTIFF* gains the OGC GeoTIFF standard; *Astronomy* gains the FITS WCS
    papers; *BIDS (MRI)* gains a link to the current specification.
  - Left as they were: the astrophysical-simulation entry uses IVOA SimDM for its descriptive
    core only, and its second link (FAIR principles) is a guideline rather
    than a metadata standard.
- **BIDS suggestions re-checked against BIDS 1.11.2** (`utils/bids.py`),
  rule by rule. Findings:
  - `RepetitionTime` and `VolumeTiming` are alternatives: a functional
    image with `VolumeTiming` was wrongly reported as missing its timing.
  - For `dwi`, `PhaseEncodingDirection` and `TotalReadoutTime` are only
    recommended (required when fieldmaps with opposite phase encoding
    exist). They no longer raise the "dataset incomplete" flag; a plain
    suggestion remains (`BIDS_DWI_RECOMMENDED_MISSING`).
  - `Authors` is only recommended when there is no `CITATION.cff`; one at
    the dataset root now silences the suggestion (NIfTI and OME-Zarr).
  - A bare `DatasetDOI` (`10.x/…`) is deprecated; it now gets a suggestion
    to write it as `doi:` or `https://doi.org/` (`BIDS_DOI_BARE`).
  - Deprecated suffixes (`FLASH`, `PD`, `T2star`, `phase`) are reported with
    their replacement (`BIDS_DEPRECATED_SUFFIX`), also when no sidecar exists.
  - BIDS Microscopy's model field is `ManufacturersModelName`;
    `InstrumentModel` is not a BIDS field. The check, the parser and the
    standardizer now use the BIDS name and still accept the old one.
  - `derived_from` in `samples.tsv` no longer counts as Biosample/Specimen
    information.
  - Removed two claims BIDS does not make ("BIDS expects millimetres",
    ORCID recommended by BIDS). Rules confirmed as stated: `Name` and
    `BIDSVersion` required; `License`, `species`/`strain`/`sex`/`age`
    recommended; `TaskName` required for functional images; `.bval`/`.bvec`
    required for `dwi`; `PixelSize`/`PixelSizeUnits` required for Microscopy.
  - Suggestion labels now read "BIDS 1.11" (was "BIDS 1.9.0"); "BEP031"
    became "BIDS Microscopy".
- Tests: `tests/test_standards_links.py` (well-formed https links, FR extra
  links in step with EN, the old dead URLs stay gone). 393 passing.

---

## 2026-11-29 — Interface reorganisation

Layout and workflow changes only; no parser or standardizer behaviour changed.

- **Toolbar replaces the sidebar.** *Load File* and *Load Folder* stay as
  buttons; export, write-back, integrity and view actions moved into four
  menus. Disabled actions explain why in a tooltip.
- **Batch file list.** A loaded folder appears in a side list (✔ / ⚠, file
  name, flag count) with a name filter and a "show only…" filter (flagged,
  clean, missing required fields, or one specific flag). It replaces the
  file drop-down, which did not cope with hundreds of files. Column sorting
  is off until a header is clicked, so files keep their load order.
- **Status strip** above the tabs: flags / suggestions / missing counts,
  clickable to jump to the Curation or Recommended tab.
- **Recommended Fields** rebuilt: suggestions first, then a table of fields;
  search box (`Ctrl+F`), *Show empty fields* toggle, and missing required
  fields marked in place.
- **Auto-detected format and context.** The drop-downs are hidden unless the
  extension is ambiguous; a label shows what was detected.
- **Folder loads are single-format.** The most common file type picks the
  format (previews and sidecars such as `.jpg` or `.xml` only count when
  nothing else is there) and other files are skipped (count shown in the status bar). Loading a single
  file leaves batch mode.
- **Removed** the *Load OME-Zarr Folder* button: *Load Folder* now accepts a
  `.zarr` folder directly.
- Drag and drop of files and folders, status bar messages, shortcuts
  (`Ctrl+O`, `Ctrl+Shift+O`, `Ctrl+E`, `Ctrl+Shift+E`, `Ctrl+F`), and `QSettings` persistence of
  window size, language and last folder.
- Accessibility: status uses a glyph as well as a colour.
- Code: new `ui/` package (`file_list.py`, `status_strip.py`,
  `fields_view.py`); about 30 new EN/FR `ui_*` strings; `main.py` shrank
  accordingly.
- Batch loading no longer fails silently: the worker always reports back, a
  failed curation-flag step still lists the files, and the status bar shows
  how many files could not be read (a message box appears if none could).
- Batch loading shows its progress to the end: the progress dialog used to
  close when the last file was parsed while the checksum / duplicate step
  (slow on large folders) still ran with no feedback. It now stays open,
  switches to "Checking duplicates and integrity (n/N)", and the status bar
  says the folder is being read. `compute_curation_flags()` takes an optional
  `progress(done, total)` callback for this.
- Tests: `tests/test_ui_widgets.py` (6 new, 379 total passing).
- Screenshot regenerated.

Not done: collapsible grouped sections in Recommended Fields, a non-modal
progress indicator in the status bar (batch loading still uses
`QProgressDialog`), click-to-enlarge preview, and a HiDPI / screen-reader
audit.

---

## 2026-11-28 — Shapefile and GeoJSON support

Driven by FRDR deposit 1811 (a study-area polygon published twice, as
`study_corridor_250m.shp` and `.geojson`).

- New format **Vector** (`.shp`, `.geojson`) with context *Vector GIS*. A
  shapefile is read from its binary headers and its `.shx`, `.dbf`, `.prj` and
  `.cpg` companions without a GIS library; geometry is never read. GeoJSON is
  parsed up to 128 MB.
- Reports geometry type, feature count, CRS (name, geographic or projected,
  unit, EPSG), bounding box, Z/M values, attribute table schema, text encoding
  and the companion files present. Key names match the GeoTIFF/LAS contexts.
- Checks against ISO 19115 / Shapefile / RFC 7946, with EN/FR suggestions:
  missing or truncated shapefile parts, `.shx`/`.dbf` record mismatch, no
  `.prj` or EPSG match, no `.cpg`, 10-character field names, no ISO record,
  GeoJSON legacy `crs` member, projected coordinates in a WGS 84 file, false
  precision, empty geometries, a layer name that differs from the file name,
  and a `.shp`/`.geojson` pair that disagree on extent. Five new curation
  flags: `SHAPEFILE_INCOMPLETE`, `SHAPEFILE_TRUNCATED`,
  `VECTOR_COUNT_MISMATCH`, `VECTOR_TWIN_MISMATCH`,
  `VECTOR_COORDS_OUT_OF_RANGE`.
- Findings on the real deposit: the pair agrees on extent and record count and
  the `.prj` is WGS 84, but the GeoJSON layer is named `study_area_buffer_500m`
  while the files say `250m`, its coordinates carry 15 decimals, and neither
  file has a metadata record.
- 22 new tests (373 total). New files: `metadata_parsers/vector_parser.py`,
  `standardizers/vector_standardizer.py`,
  `metadata_profiles/vector_profile.py`, `tests/test_vector_parser.py`.

---

## 2026-11-27 — EyeLink eye-tracking support (.asc)

Driven by FRDR deposit 1835 (fMRI and eye tracking in a conditioned pain
modulation study): 334 EyeLink II CL recordings exported to `.asc`, 500 Hz,
right eye, 2 to 14 MB each.

- New format **EyeLink** (`.asc`) with context *Eye Tracking*. One streaming
  pass per file; samples are counted, never kept (all 334 files parse in 30 s).
- Reports tracker model, software, camera and serial number, sampling rate
  (header and observed from timestamps), recorded eye, tracking method, filter,
  pupil measure, screen resolution and refresh rate, screen distance/size when
  the experiment logged them, calibration type, grade and error, share of
  missing samples, and counts of blocks, fixations, saccades, blinks, trials
  and input events. Field names follow the BIDS eye-tracking extension
  (BEP020).
- Suggestions (EN/FR) and flags: `EYELINK_TRUNCATED`, `EYELINK_POOR_VALIDATION`,
  `EYELINK_HIGH_MISSING` (over 50% of samples), `EYELINK_HEADER_IDENTIFIERS`;
  plus suggestions for a missing validation, rate mismatch, missing date or
  screen geometry, no original EDF and no study context.
- Findings on the real deposit: 307 of 334 files have no validation (calibrated
  once per session), the median file has 22% missing samples, and the header
  date and operator were removed by the depositor but the screen distance has
  no unit.
- 16 new tests (351 total). New files: `metadata_parsers/eyelink_parser.py`,
  `standardizers/eyelink_standardizer.py`,
  `metadata_profiles/eyelink_profile.py`, `tests/test_eyelink_parser.py`.

---

## 2026-11-26 — Cryo-EM support (MRC, EER, EPU)

Driven by FRDR deposit 1877 (raw single-particle cryo-EM, Falcon 4i on a
Glacios): each acquisition is four files (`.mrc`, `_EER.eer`, `.xml`, `.jpg`)
plus one gain reference for the whole set.

- New format **CryoEM** (`.mrc`, `.mrcs`, `.eer`) with context *Cryo-EM*.
  Header-only: the MRC2014 header, the EER BigTIFF tags and the EPU `.xml`
  sidecar are read, never the pixels or frames.
- Reports pixel size, voltage, magnification, defocus, total dose (e⁻/Å²),
  dose rate, exposure, frames, detector, energy filter, apertures,
  microscope, software and date, plus which files of the acquisition and
  which gain reference are present.
- Checks against MRC2014 / EMPIAR / REMBI: truncated MRC, missing sidecar,
  movie or gain reference, pixel size that disagrees between MRC and XML,
  and no biosample/specimen preparation. Four new curation flags:
  `CRYOEM_TRUNCATED`, `CRYOEM_NO_SIDECAR`, `CRYOEM_PIXEL_MISMATCH`,
  `CRYOEM_NO_GAIN_REF`. Suggestions and labels are in EN and FR.
- Thumbnails: middle MRC section, or the EPU `.jpg` for an `.eer`.
- 19 new tests (335 total). New files: `metadata_parsers/cryoem_parser.py`,
  `standardizers/cryoem_standardizer.py`,
  `metadata_profiles/cryoem_profile.py`, `tests/test_cryoem_parser.py`.

---

## 2026-11-23 — French field labels and standards text, LICENSE

- The metadata field labels in the Recommended Fields tab, the units that
  are words (days, cells, planes...), and the Metadata Standard Info dialog
  are now translated when the language is FR. They live in
  `metadata_profiles/labels_fr.py` and `standards_fr.py`; the English
  profiles and registry are unchanged and remain the fallback. Exported
  JSON/CSV keys and values are not translated.
- The fixed words in the Recommended Fields rendering (channel lines,
  dataset inventory, NetCDF variables) go through `tr()` as well.
- "Metadata Standard Info" now has a tooltip, so every sidebar and top-bar
  button has one.
- Added the missing `LICENSE` file (MIT, as the README states).
- New `tests/test_translations_fr.py`: every profile label needs a French
  entry and the standards tables must match the English structure.

## 2026-11-19 (later) — AIM segmentation volumes

- Run-length segmentation blocks (`_seg.aim`, type `0x00150001`) are now
  decoded: new fields *Segmented Object Voxels*, *Volume* (mm³) and *Fraction
  of Matrix* (%), and the thumbnail shows the mask's middle slice.
- Layout was reverse-engineered, not taken from a spec: block size, background
  and foreground bytes, then alternating run lengths where each `0xFF` byte
  counts 254. Checked on the real deposit: runs sum exactly to the voxel count
  for all 64 segmentations, and the mask overlays the bright (bone) structures
  of the parent volume. A block that does not add up is reported as "not
  decoded", never guessed.
- The log's "Average data value (approx.)" for a segmentation does not match
  the decoded foreground (1.87% implied vs 0.98% counted for `ll01`), so it is
  not used.
- Deliberately not computed: per-object counts, BV/TV and morphometry. Those
  are analysis, not metadata.
- 15 new tests (309 total).

---

## 2026-11-19 — Scanco micro-CT (AIM) support

Driven by FRDR deposit 1925 (Lost Lagoon 2018 threespine stickleback micro-CT:
64 samples, each a reconstructed `.aim` volume of 0.5-2 GB, a `_seg.aim`
segmentation, a `.txt` header dump and an Amira `.hx` script). None of these
could be opened before.

- New format **AIM** (`.aim`) with context *Micro-CT (Scanco)*, profile with
  units, standards entry (REMBI) and required-fields list. Header only: the
  whole 128-volume deposit loads in about 3 s.
- Both on-disk versions are read: AIM 020 (VAX F-float voxel size) and the
  64-bit AIM 030 that Scanco switches to above 2 GB (2 of the 64 samples).
- Fields: matrix/voxel/physical size, voxel type, scanner codes, tube voltage
  and current, integration time, projections, acquisition date, source scan
  file, specimen label, density calibration, grey-value statistics; for
  segmentations the processing chain, Gaussian filter and thresholds (in
  mg HA/ccm) and the link to the parent volume.
- Companion files: the `.txt` is cross-checked against the header; the `.hx`
  is checked for target file (exact case), matrix size and header offset.
- New curation flags `AIM_TRUNCATED`, `AIM_HX_BROKEN_LINK`; suggestions (EN/FR)
  for case-mismatched or inconsistent `.hx`, `.txt` that disagrees with the
  header, instrument identified only by numeric codes, and missing
  Biosample/Specimen information.
- *Load Folder* on a root that only holds one sub-folder per sample now finds
  the files in the tree and selects the format automatically.
- Thumbnail: middle axial slice of an uncompressed volume (one slice read).
- `.aim` files are MD5-hashed only up to 64 MiB so a folder of volumes does not
  read tens of GB on load; use *Verify Manifest* for whole-file fixity.
- 28 new tests (294 total). New files: `metadata_parsers/aim_parser.py`,
  `standardizers/aim_microct_standardizer.py`,
  `metadata_profiles/aim_microct_profile.py`, `tests/test_aim_parser.py`. No new
  dependencies.
- Checked on the real deposit: 128 `.aim` parsed with no errors. Findings for
  the depositor: all 64 `.hx` scripts load `LL01.AIM` (upper case) while the
  files are `ll01.aim`, which breaks on case-sensitive systems; the 64 samples
  come from only 28 source scans (each scan holds 2-3 specimens, e.g.
  `HJ_SB17_LL12_LL01_LL26`), so crops of one scan are not independent
  acquisitions; species, specimen preparation and scanner model are not in the
  files.

---

## 2026-09-29 — MRI (NIfTI/BIDS) and light-sheet (OME-Zarr) support

Driven by FRDR deposit 1828 (mouse TBI: 10 animals x 3 MRI sessions in BIDS,
plus 24 light-sheet OME-Zarr volumes packed in 3-18 GB `.tar` files). None of
these formats could be opened before.

- New formats **NIfTI** (`.nii`, `.nii.gz`) and **OME-Zarr** (`.zarr` folder or
  uncompressed BIDS `.tar`, read in place), with contexts *Neuroimaging (BIDS)*
  and *Microscopy (OME-Zarr)*, profiles with units, standards entries and
  required-fields lists.
- **Standards suggestions** (BIDS 1.9.0, NIfTI-1, ARRIVE 2.0, OME-NGFF, REMBI)
  in the Recommended and Curation tabs, EN/FR: license/authors/DOI missing,
  template text, unresolved Bruker placeholders (`VisuCoilReceiveName`...),
  missing required sidecar fields, animal descriptors absent from
  `participants.tsv`, no sform, Biosample/Specimen not recorded.
- New curation flags `BIDS_TEMPLATE_METADATA`, `BIDS_DATASET_INCOMPLETE`,
  `NIFTI_NO_SFORM`.
- *Load Folder* recurses into a BIDS dataset root; new *Load OME-Zarr Folder*
  button; `.nii.gz` sidecar export no longer risks colliding with the BIDS JSON.
- Added `nibabel` to `requirements.txt`. 24 new tests (266 total).
- New files: `utils/bids.py` (compound extensions, BIDS entities/sidecar
  inheritance, placeholder detection, standards suggestions),
  `metadata_parsers/nifti_parser.py`, `metadata_parsers/omezarr_parser.py`,
  `standardizers/nifti_neuroimaging_standardizer.py`,
  `standardizers/omezarr_microscopy_standardizer.py`,
  `metadata_profiles/nifti_bids_profile.py`,
  `metadata_profiles/omezarr_microscopy_profile.py`,
  `tests/test_nifti_bids.py`, `tests/test_omezarr_parser.py`.
- Checked on the real deposit: 120 NIfTI + 24 tars parsed with no errors.
  Findings for the depositor: all MRI sidecars carry unresolved Bruker
  placeholders and no license/authors; `participants.tsv` has only
  `participant_id`; every tar ships SPIMprep's template
  `dataset_description.json`; LD17/LD18 `gfap_AAV` lack NA and magnification;
  Z pixel size differs between tars (3.0, 4.0, 3.342 µm); the sidecar names
  the instrument "Ultramicroscope Expert" while the device key is `Blaze`.
- Known limits: loading a multi-GB tar from *Load File* takes ~15 s on the UI
  thread; the atlas/result CSVs are not images and are not covered; no
  write-back for these formats.

---

## 2026-09-28 — Verify a dataset against its MANIFEST.sha256

Repositories such as FRDR ask depositors for a `sha256sum`-format manifest,
but the app could only re-check its own MD5 `checksums.json`. Found while
curating an 878 GB / 25 595-file release whose manifest omitted two files.

- New sidebar button **Verify Manifest** (Integrity group; always enabled,
  since it works on a folder rather than on loaded files). Pick the
  manifest; the app runs two stages:
  1. **Coverage** (names only, a few seconds for 25 k files): files on disk
     not in the manifest, and files in the manifest not on disk. The
     manifest itself is ignored. The dialog offers "Verify Checksums (N GiB)".
  2. **Checksums** (on request): streaming SHA-256 in a `QThread` with a
     `QProgressDialog` (percent of bytes, current file) and a Cancel button
     that stops between chunks and still reports what was checked.
     Result classes: `OK`, `MODIFIED`, `MISSING`, `UNREADABLE`,
     `UNSAFE_PATH` (absolute or `..` paths are never opened).
- Parsing accepts CRLF, the `*` binary marker, `./` prefixes and upper-case
  hex; unparseable lines (including sha256sum's backslash-escaped ones) and
  duplicate paths are counted and reported, not fatal.
- Lists in the dialog are capped at 200 entries per section.
- On the real FRDR 1777 release the coverage stage reports exactly
  `.Rhistory` and `O28/prfs/frombqavs/Oshell25mix-BQav0841.rprof` as
  unlisted, 0 missing, in about 4 s. The full hash of that release
  (878 GiB) was not run and is not part of the tests.
- New files: `utils/manifest.py` (Qt-free), `tests/test_manifest.py`.
  `ManifestVerifyWorker` in `main.py`; 23 EN/FR strings.
- Tests: 242 (was 219). One test reads the real release's manifest and file
  names only and is skipped when that folder is not present.

---

## 2026-09-28 — FITS: all HDUs, more header keys, WCS validity check

The FITS parser read 19 fixed keys from the primary header only, so
multi-extension files (empty primary, image in an extension), tables and
compressed images were effectively invisible.

- **HDU inventory** for every HDU, from header cards only (no pixel or
  table data is read): type (image / binary table / ASCII table /
  compressed image), name, shape and dtype (unsigned types recognised via
  BZERO), or table row count and column names/formats/units (first 50
  columns listed, full count kept). Compression type for compressed images.
- **Science-extension fallback:** when the primary HDU holds no image,
  `BITPIX`, `NAXIS1/2` and any of the original keys missing from the
  primary (WCS, `BUNIT`…) come from the first 2-D image HDU, so
  `DimensionX/Y` and `BitsPerPixel` no longer report an empty primary's
  values. Primary-header values always win when present.
- **New keys:** AUTHOR, ORIGIN, CREATOR, DATE, TIMESYS, MJD-OBS, DATE-END,
  OBSERVER, PROPOSID, BUNIT, BSCALE/BZERO, CD and PC matrices, CUNITn,
  LONPOLE/LATPOLE (LATPOL accepted), plus HISTORY and COMMENT card counts
  (counted, not stored).
- **WCS check** with `astropy.wcs.WCS`, guarded so a malformed WCS never
  aborts parsing: reports whether a celestial WCS is valid and the pixel
  scale in arcsec/pixel (`WCS_Valid`, `WCS_PixelScaleX/YArcsec`).
- Standardized output: the 20 existing keys are unchanged; new keys are
  emitted only when the file has them. `HDUCount` was added to the FITS
  required fields so a partly unreadable file is flagged. Profile labels
  and the "Astronomy" standards entry updated (coverage and limits).
- Known limit: only the first 2-D image HDU feeds the summary fields, so
  per-detector WCS in a multi-image mosaic is not itemised. Table-only
  FITS files are still flagged for missing `DimensionX/Y`.
- Tests: 219 (was 207), synthetic multi-extension, table, compressed,
  unsigned, WCS and corrupt-file cases in `tests/test_fits_parser.py`.

---

## 2026-09-28 — PPMstar simulation output support (astrophysics dataset FRDR 1777)

Prompted by curating a stellar-hydrodynamics release (7 PPMstar runs,
878 GB, 25 595 files). The app's only astronomy path was FITS, and the
release contains no FITS: none of its extensions (`.rprof`, `.hstry`,
`.aaa`–`.bbb`, `.include`, `.F`) could even be opened.

- New format **PPMstar** / context **Astrophysical Simulation**. One parser
  recognises each file kind by extension and location:
  - `.rprof` — radial profiles of a dump. ASCII despite the dataset README
    calling it binary. Extracts the run banner (dump, cycle, problem time,
    dt, Courant, ranks/threads, grid), the ~33 profile tables (names, row
    counts, radial range), the free-text run description and the code's
    integer/real parameter blocks (heating/burning switches, boundary
    radii, luminosity). `frombqavs/*BQav*.rprof` is handled as its own
    single-table variant.
  - `.hstry` — dump range, simulated time span, dt range, max Mach number,
    wall-clock span, and **repeated dump records**: every run was
    restarted from earlier checkpoints, so some dump numbers appear 2–3
    times with different times.
  - Raw float32 cube blocks (`.aaa`… in `moms/`) — headerless, so geometry
    is inferred from file size (10 variables × (n+2)³), sibling files give
    the sub-cube layout and completeness, and the run's `variables.json`
    (searched up to 4 folders up) supplies variable names/units and the
    dump time. Cube data is never read; files are up to 2.3 GB.
    The same extensions under `prfs/` are reported as opaque internal
    companion arrays.
  - `.include` (initial 1-D stratification: MESA model, radial table,
    base-state constants) and `-flags.F` (setup file, opacity model).
- New curation flags `INCOMPLETE_DUMP`, `UNDOCUMENTED_VARIABLES`,
  `RESTART_RECORDS`.
- `utils/curation_flags.py` no longer MD5-hashes files above 1 GiB
  (`MAX_MD5_BYTES`): a single-file load runs on the UI thread and would
  have read up to 2.3 GB per cube. Fixity for such files belongs to the
  dataset's `MANIFEST.sha256` (see "Verify Manifest", above).
- New files: `metadata_parsers/ppmstar_parser.py`,
  `standardizers/ppmstar_simulation_standardizer.py`,
  `metadata_profiles/ppmstar_simulation_profile.py`,
  `tests/test_ppmstar_parser.py`. Registered in `main.py`,
  `profile_registry.py`, `standards_registry.py`,
  `required_fields_registry.py`.
- Tests: 207 (was 189).

---

## 2026-09-15 — Sidebar readability: contextual LiDAR section, tooltips, readable WKT

Three small UI readability fixes, prompted by using the app with a real
LAS file:

- The **LiDAR** sidebar section (Analyze Point Classification) used to
  always be visible with its button greyed out for non-LAS files. It now
  only appears at all when the loaded file's format is LAS, instead of
  sitting in the general sidebar disabled.
- Every sidebar button now has a tooltip describing what it does on
  hover (Load File/Folder, the three Export buttons, Write Metadata,
  Toggle Preview — the rest already had one).
- A CRS's WKT definition is commonly 1000+ characters on a single line
  (nested datum/ellipsoid/projection parameters), which was unreadable
  in the Recommended Fields tab. It's now shown indented by nesting
  depth (`utils/wkt_display.py`, via `pyproj`'s built-in pretty-printer)
  for display only — the value written to JSON/CSV/sidecar exports and
  used for write-back stays the original single line, so nothing that
  reads that field elsewhere is affected.

## 2026-09-15 — Add on-demand LAS point classification analysis

Asked whether the "point classification scheme / flight parameters not
covered" gap noted in the LAS support commit's `standards_registry.py`
entry could be solved. Verified what's actually derivable before
committing to an approach: point classification, scan angle, GPS time,
and flight-line ID all live in the point *records*, not the header, and
are genuinely readable; sensor model and flying height are not stored
anywhere in a LAS/LAZ file at all (header or points) — confirmed by
inspecting `laspy`'s point-format dimension list directly rather than
assuming.

- Added `analyze_las_point_data()` to `metadata_parsers/las_parser.py`:
  reads point records in bounded-size chunks (`laspy.chunk_iterator()`,
  2M points/chunk) so memory stays flat regardless of point count.
  Reports a classification histogram (mapped through the ASPRS standard
  code table — Ground/Building/Vegetation/Water/etc., with a generic
  fallback for reserved/user-definable codes), scan angle min/max
  (handles both the legacy `scan_angle_rank` and extended-format
  `scan_angle` field names), GPS time min/max plus which GPS time
  encoding the file uses (only for point formats 1/3/6/7/8/9/10, which
  store it), and a flight-line count (distinct `point_source_id`
  values).
- Found and fixed a real bug while testing against a legacy point format
  (0-5): `classification` (and `scan_angle_rank`) come back from `laspy`
  as `SubFieldView` objects on those formats — sub-byte packed-field
  wrappers, not plain arrays — so `.tolist()` failed. Fixed with
  `np.asarray(...)` before conversion, verified against both a legacy
  and an extended-format synthetic fixture.
- Deliberately **not** wired into `parse_las_metadata()` or the normal
  load path — decompressing and scanning every point is much slower than
  the header-only read this format was built around; doing it
  automatically for every file in a folder batch would defeat that
  design entirely. Exposed instead as a new sidebar action, "Analyze
  Point Classification" (new `LiDAR` group, between Integrity and View),
  enabled only when the *currently displayed* file's format is LAS —
  same enable/disable pattern as `write_metadata_btn`.
- The result dialog explicitly states the sensor/flying-height
  limitation rather than leaving it implicit, so a curator doesn't waste
  time looking for a field that was never coming.
- 7 new tests in `tests/test_las_parser.py` (classification name lookup,
  classification breakdown, scan angle range, GPS time presence/absence
  across point formats, missing-file handling).
- Bilingual (EN/FR), including the classification names' surrounding
  labels — the ASPRS classification names themselves stay in English
  (a controlled vocabulary term, same treatment as CF `standard_name` for
  NetCDF).
- Full suite: 189/189. Visual GUI verification wasn't possible this
  session — the same display-capture issue from the previous session
  persisted (one monitor renders black regardless of content) — so this
  relied on the automated tests plus direct interactive verification of
  `analyze_las_point_data()` against hand-built synthetic fixtures
  (legacy and extended point formats) for confidence.

## 2026-09-15 — Add LAS/LAZ LiDAR support

The user added `Inspect_LAS_Script.R` to `CUR_Res_CurationTools/Scripts/`
and asked whether it could be brought into IMetVi. It's a header-only
inspector for LiDAR point cloud files (.las/.laz) — a natural addition
alongside GeoTIFF and NetCDF in the existing Remote Sensing family.

- Added `metadata_parsers/las_parser.py` (via `laspy`, with `pyproj` for
  CRS and `lazrs` as the LAZ decompression backend): reads only the LAS
  header/VLRs — point data is never decompressed, matching the R
  script's fast, header-only design. Reports LAS version, point format
  (decoded from the numeric Point Data Format ID into what each point
  record stores — XYZ only, +GPS time, +RGB, +NIR), point count, 3D
  bounding box, CRS (via `header.parse_crs()`, which reads whichever VLR
  the file uses), generating software, and creation date.
- Added `standardizers/las_lidar_standardizer.py` and
  `metadata_profiles/las_lidar_profile.py`, registered as a new
  `Remote Sensing (LiDAR)` context (`FORMAT_REGISTRY["LAS"]`,
  extensions `.las`/`.laz`).
- Unlike GeoTIFF (a TIFF with no CRS silently falls back to the plain
  TIFF parser), a LAS/LAZ file with no embedded CRS is common and still
  a valid, useful point cloud — `REQUIRED_FIELDS_REGISTRY["LAS"]` does
  not include `CRS_EPSG`. Instead, added a general `NO_CRS_FOUND`
  curation flag (`utils/curation_flags.py::_lacks_crs()`) that fires for
  *any* context reporting an empty `CRS_WKT` (GeoTIFF, NetCDF, LAS
  alike) — mirroring the R script's own behavior, which doesn't error on
  a missing CRS, just asks the curator to confirm it's documented
  elsewhere (e.g. a README).
- `standards_registry.py` gained a `Remote Sensing (LiDAR)` entry
  (ISO 19115 + ASPRS LAS spec), honestly noting what a header-only read
  can't cover: point classification scheme and acquisition parameters
  (sensor, flying height, scan angle) require reading full point
  records, not just the header.
- Unlike LIF/CZI, `laspy` can write files, so tests use real synthetic
  `.las` fixtures rather than mocks: 9 tests in
  `tests/test_las_parser.py`, plus 3 more in `tests/test_curation_flags.py`
  for the new `NO_CRS_FOUND` flag (fires only when `CRS_WKT` is present-
  but-empty, never when the key is absent for non-georeferenced formats).
- Added `laspy>=2.5`, `lazrs>=0.5`, `pyproj>=3.5` to `requirements.txt`.
- Verified by hand-building and re-reading a synthetic LAS file with a
  real CRS (EPSG:26920) through the actual parser code in an interactive
  session — every field matched exactly (version, point format, point
  count, bounding box, CRS). Interactive GUI screenshot verification
  wasn't possible this session due to a display-capture issue unrelated
  to the code change (one monitor consistently rendered black regardless
  of content); the full automated suite (182/182) and the direct
  read/write verification stand in for it.

## 2026-08-27 — Batch Compliance Summary

Asked for a recommendation on what would most complement the app's
existing curation work, given two options: (1) let researchers supply
the fields no standard extracts automatically (Biosample/Specimen,
lineage, etc.), or (2) a dataset-wide compliance summary reusing data the
app already computes per file. The user picked the second — smaller
scope, no new extraction, just aggregation.

- Added `utils/compliance_summary.py`: `compute_batch_compliance_summary()`
  aggregates each loaded file's `_MissingFields` and `_CurationFlags`
  into `{total_files, fully_compliant, missing_field_counts,
  curation_flag_counts, ...}` — pure aggregation, no new parsing.
- Added a **Batch Compliance Summary** button (Export group in the
  sidebar) opening a dialog: "N / M files fully compliant," then missing
  required fields and curation flags each ranked by how many files they
  affect (human-readable field labels via `format_label()`). Reuses the
  existing `_current_batch_sources()` helper and the same
  dialog-with-QTextEdit pattern as `verify_integrity()`.
- Bilingual: added `btn_batch_compliance`, `tooltip_batch_compliance`, and
  five `compliance_*` keys to both `i18n/strings_en.py` and
  `strings_fr.py`.
- 6 new tests (`tests/test_compliance_summary.py`).
- Verified against a real 38-file OME-TIFF batch (the same STED dataset
  from the earlier OME-TIFF review): correctly reported "1 / 38 files
  fully compliant" with "DIMENSION_OUTLIER: 37 file(s)" — matching the
  per-cell-crop dimension variation already identified in that dataset,
  confirming the aggregation lines up with what was already known about
  the batch.

## 2026-08-26 — Widen thumbnail preview to fill the sidebar column

The preview box stayed at its old 160×160 size after the sidebar widened
to 260px in the previous change, leaving blank space on either side
instead of filling the column.

- `main.py`: added a shared `SIDEBAR_WIDTH = 260` module constant, used
  for the sidebar's fixed width, the thumbnail label's size
  (`SIDEBAR_WIDTH × SIDEBAR_WIDTH`), and the pixmap scale target — so the
  preview box now fills the full column width while staying square, and
  the three values can't drift out of sync if the width changes again.
- Verified interactively: preview box now spans the sidebar's full
  width; a loaded image scales to fit (aspect ratio preserved, so a
  non-square source letterboxes within the square box, as expected).

## 2026-08-26 — Fix truncated French button labels (sidebar layout)

The user reported that French button labels ("Écrire les métadonnées
dans le fichier", "Enregistrer les sommes de contrôle", etc.) were
clipped in the sidebar — French routinely runs longer than English and
the sidebar's fixed 200px width was sized for English text.

- `main.py`: moved the thumbnail preview panel from beside the sidebar to
  stacked below it (`left_column_widget`, a `QVBoxLayout` containing the
  sidebar then the preview), freeing horizontal space to widen the
  sidebar from 200px to 260px without shrinking the tab area.
- No behavioral change — same buttons, same groups, same preview toggle;
  only the container layout changed.
- Verified interactively: switched to French, confirmed every sidebar
  label now renders in full ("Écrire les métadonnées dans le fichier",
  "Enregistrer le fichier JSON associé", "Vérifier l'intégrité" all fit
  without clipping), preview panel renders correctly below the sidebar.

## 2026-08-26 — Add General / EXIF context for TIFF; fix context-routing bug

The user pointed out that TIFF is a general-purpose container, not just a
microscopy format — it's equally common for scans, scientific
illustrations, and general photography, and the app should offer more
than "Microscopy" for it.

- Added `standardizers/tiff_general_standardizer.py`, mapping TIFF's
  baseline tags (`DateTime`, `Artist`, `Copyright`, `Make`/`Model`,
  resolution — the EXIF-equivalent fields available without a
  microscopy-specific schema) into the same field names JPG uses, so it
  reuses the existing `General / EXIF` profile and standards-registry
  entry. It does **not** claim IPTC/XMP coverage — this app's TIFF
  parser only reads baseline tags, unlike the JPEG path — so
  `standards_registry.py`'s `General / EXIF` entry was updated to say so
  explicitly rather than implying TIFF gets the same coverage as JPEG.
- **Found and fixed a real routing bug while implementing this.**
  `FORMAT_STANDARDIZERS` was keyed by format name alone
  (`{"TIFF": standardize_tiff_microscopy_metadata, ...}`), so even though
  `FORMAT_REGISTRY["contexts"]` was a list (implying a format could offer
  more than one), the app always used the same standardizer regardless
  of which context was selected in the UI. A separate `CONTEXT_REGISTRY`
  dict existed and looked like it should have handled this — it never
  actually did; nothing in `main.py` ever read it. It's now removed.
  Fixed by re-keying `FORMAT_STANDARDIZERS` as `{format: {context: fn}}`
  and adding `get_standardizer(format_name, context_name)`, used at both
  call sites (`process_file()`, `FolderLoadWorker.run()`).
- `metadata_profiles/required_fields_registry.py` got the same
  (format, context) treatment where needed: TIFF's entry is now a
  `{context: [fields]}` dict (Microscopy needs `ObjectiveName`/`NA`/
  `Magnification`; General / EXIF needs `CameraMake`/`CameraModel`
  instead) — `get_required_fields()`/`compute_missing_fields()` accept an
  optional `context_name` and handle both the old flat-list shape (every
  other format) and the new nested shape.
- 14 new tests: `tests/test_tiff_general_standardizer.py`,
  `tests/test_format_standardizer_routing.py` (pins the routing fix
  directly — including a test that every `FORMAT_REGISTRY` context
  resolves to a real standardizer, to catch the two registries drifting
  out of sync again), and extensions to `tests/test_required_fields.py`.
  Also caught and fixed a real bug in `tiff_general_standardizer.py`'s
  own resolution-parsing helper while writing its tests (a zero
  denominator wasn't handled correctly).
- Verified interactively: loaded the same TIFF under both contexts —
  *Microscopy* showed the full REMBI field set with its own
  missing-fields warning (`Pixel Size X/Y`, `Objective`, `Numerical
  Aperture`, `Magnification`); switching to *General / EXIF* and
  reloading showed camera/date/resolution fields with a completely
  different missing-fields warning (`Acquisition Date`, `Camera Make`,
  `Camera Model`) — confirming the standardizer genuinely changes with
  context, not just the field labels.

## 2026-08-26 — Add GeoTIFF band data type and pixel interpretation (ISO 19115 review)

The user asked whether a GeoTIFF test file's metadata was correct and
sufficient per ISO 19115. Verified the app's output against the file
directly with a standalone `rasterio.open()` inspection (CRS, transform,
resolution, bounds, dtype, band tags) rather than assuming correctness.

- **Correct, verified against ground truth:** CRS (EPSG:2961 — NAD83(CSRS)
  / UTM zone 20N), bounding box, and 1.0 m pixel resolution all matched
  the file exactly; bounding box, resolution, and raster width/height were
  also internally consistent (`(max_x - min_x) / pixel_size == width` and
  the same for height) — a good sign the parser was correct here (unlike
  the CZI unit bug from the same review session).
- **Gap found: band data type was never extracted.** `rasterio` exposes
  it directly (`ds.dtypes`), and every other format in the app (TIFF, CZI,
  LIF) reports a bit depth/data type — GeoTIFF's omission was an
  inconsistency, not a deliberate one. Added `DataType` to
  `metadata_parsers/geotiff_parser.py`, the standardizer, the profile, and
  `REQUIRED_FIELDS_REGISTRY["GeoTIFF"]` (so its absence would now be
  correctly flagged if a file genuinely lacked it).
- **Added: pixel interpretation (`AREA_OR_POINT`).** Whether a coordinate
  refers to a pixel's center or corner (GeoTIFF's `GTRasterTypeGeoKey`)
  matters for sub-pixel georeferencing precision. Added as
  `PixelInterpretation`, informational only (not in the required list)
  since many valid GeoTIFF writers never set this tag.
- Updated `standards_registry.py`'s Remote Sensing "covered" list to
  mention both new fields.
- 3 new/extended tests (`tests/test_geotiff_parser.py`,
  `tests/test_standardizers.py`).
- Verified against the user's actual file: `Band Data Type: float32` and
  `Pixel Interpretation: Area` both now appear in the Recommended Fields
  tab, matching the direct `rasterio` inspection exactly.

## 2026-08-26 — Fix CZI pixel size unit bug and NA sentinel (REMBI review)

The user asked whether a CZI file's metadata was correct and complete
against REMBI. Rather than eyeballing it, dumped and inspected the file's
raw OME/Zeiss XML directly (`czifile.CziFile(...).metadata()`) to confirm
findings against ground truth instead of assumption.

- **🔴 Pixel size understated by 1,000,000×.** Zeiss's
  `Scaling/Items/Distance/Value` is in meters; the sibling
  `<DefaultUnitFormat>µm</DefaultUnitFormat>` is only a display-formatting
  hint, not a claim that `Value` is already in micrometers.
  `metadata_parsers/czi_parser.py` was passing the raw meters value
  straight through into `PixelSizeX/Y/Z`, which the profile labels
  `(µm)` — so a real 4.66 µm/pixel (confirmed against the camera's known
  ~4.65 µm native pixel pitch) displayed as `4.66e-06`. Added
  `_meters_to_micrometers()`, applied at parse time. REMBI requires
  accurate spatial calibration as core Image Acquisition metadata — this
  silently corrupted it for every CZI file.
- **🟠 NA of -1 shown as if real.** Zeiss writes `-1` into
  `NumericalAperture` as its sentinel for "not calibrated" on objectives
  without a defined NA in the instrument database (confirmed: this
  file's `Objective Name` is `Achromat S 1.0x`, a generic objective with
  no catalog NA entry). Added `_clean_numerical_aperture()`, which drops
  any value ≤ 0 (a real NA is always positive). This also makes the D1
  expected-fields check work correctly for NA — it now flags "Numerical
  Aperture" as genuinely missing instead of silently accepting `-1` as
  populated data.
- Confirmed as genuine gaps in the *source file*, not app bugs (verified
  these XML elements are simply absent): `AcquisitionDateAndTime`,
  `SizeZ`/`SizeT` (a single 2D snapshot, no Z-stack/timelapse recorded),
  the channel's fluorophore name, and `MicroscopeName` = `"No Connection"`
  (Zeiss's own placeholder for an unconfigured/disconnected microscope
  stand at acquisition time). These are real REMBI-completeness gaps for
  the researcher to address at the source, not something IMetVi can
  recover after the fact.
- Added `tests/test_czi_parser.py` — no CZI-specific tests existed
  before this (11 new tests: the two helper functions directly, plus the
  standardizer against a representative raw_metadata dict, since czifile
  has no write API for a synthetic fixture, same constraint as LIF).
- Verified against the user's actual file: pixel size now shows `4.6623`
  µm, NA is blank, and the D1 missing-fields banner correctly reads
  "⚠ Missing required fields: Numerical Aperture."

## 2026-08-26 — Fix color bleed across files in Recommended Fields

Found while reviewing a CZI file right after a NetCDF file with several
orange "no standard_name" warnings — the entire Recommended Fields tab
rendered in orange for the unrelated CZI file, not just a warning line.

Root cause: `QTextEdit.append()` with an HTML fragment leaves the
*insertion cursor's* character format at whatever the HTML ended on.
`clear()` wipes the document content but not that lingering format, so if
a colored `<span>` (the missing-fields banner, or a NetCDF variable's "no
standard_name" flag) happened to be the last thing appended, every
subsequent plain-text `append()` — including for a completely different
file loaded afterward — inherited that color, since nothing was resetting
the cursor's format in between.

- `main.py`: added `_reset_text_format()`, a static helper that resets a
  `QTextEdit`'s insertion character format via
  `cursor.setCharFormat(QTextCharFormat())`. Called right after
  `recommended_metadata_display.clear()` (undoes bleed carried over from
  a previous file's render) and immediately after each HTML-colored
  append — the missing-fields banner and each NetCDF variable line
  lacking a `standard_name`.
- Verified interactively by reproducing the exact sequence that surfaced
  it: loaded the NetCDF file (multiple orange-flagged variables, the last
  line of the tab ending in an orange span), then loaded a CZI file —
  confirmed the CZI's Recommended Fields rendered in normal black text.

## 2026-08-26 — Readable NetCDF variable list + CF-compliance flagging

The user tested a real NetCDF (`.adcp.nc`, ADCP ocean current data, 32
variables) and found the Recommended Fields tab's `Variables` line
unreadable — a single wrapped paragraph dumping a Python list repr of
pre-formatted strings like `'LRZAAP01 (m s-1) [upward_sea_water_velocity]'`.
Asked to review it against FAIR/data-documentation practice.

- `standardizers/netcdf_remote_sensing_standardizer.py`: stopped
  flattening `Variables` into display strings at standardization time —
  now kept as a list of dicts (`Name`, `StandardName`, `Units`,
  `LongName`, `Shape`), matching the pattern `Channels`/`Datasets` already
  use elsewhere. This isn't just a display fix: the flattened strings were
  also lossy for JSON/CSV export (FAIR "Reusable" — metadata should stay
  structured, not baked into a sentence).
- `main.py::render_metadata()`: added a `Variables` rendering branch — one
  line per variable (`- Name [standard_name] (units) — long_name  shape:
  [...]`), and flags any variable **missing a CF `standard_name`** with an
  orange `⚠ no standard_name (not CF-mapped)` marker. `standard_name` is
  CF's controlled-vocabulary term (FAIR "Interoperable" — I2: metadata use
  vocabularies that follow FAIR principles); a curator can now spot
  non-CF-compliant variables at a glance instead of having to know the CF
  standard name table by heart.
- Also added a generic fallback for any plain list-of-strings field
  (`CoordinateVariables`, GeoTIFF's `BandDescriptions`, etc.): joined with
  `, ` instead of printed as a Python list repr with quotes and brackets.
- Updated `tests/test_netcdf_parser.py`'s standardizer test for the new
  structured shape (was asserting a substring match on a flattened
  string; now asserts the dict fields directly).
- Verified interactively against the user's actual file: all 32 ADCP
  variables now print one per line, correctly scannable, with 9 of them
  (`time`, `distance`, `VEL_MAGNETIC_EAST/NORTH`, `TEMPPR01`, `filename`,
  `instrument_serial_number`, `instrument_model`, `geographic_area`)
  correctly flagged as lacking a CF `standard_name`.

## 2026-08-26 — Fix three issues found reviewing an OME-TIFF batch

Found while the user tested a 10-file OME-TIFF batch (Huygens-processed
STED microscopy) and asked for a review of the app in that state.

1. **Truncated dropdown text.** `Select Application` showed "Microscopy"
   instead of "Microscopy (OME)" — the combobox's width was fixed at
   whatever its first population needed, and never grew when
   `on_format_changed()` later repopulated it with longer context names
   ("Remote Sensing (NetCDF)", "General / HDF5", etc.). Fixed by setting
   `setSizeAdjustPolicy(QComboBox.AdjustToContents)` on `format_dropdown`,
   `app_dropdown`, and `file_selector_dropdown` (capped at 380px so a very
   long filename can't push the language selector off-screen). The
   underlying selected value was always correct — this was purely visual.

2. **Raw Metadata tab drowned in noise.** TIFF tags with one value per
   image strip (`StripOffsets`, `StripByteCounts`) printed every single
   number — hundreds of them for a 357-strip OME-TIFF — burying the
   actually useful OME-XML content. `metadata_parsers/tiff_parser.py`
   gained `_format_report_value()`: sequences over 8 items now print as
   `(first 8 values, ... N more, M total)` in the *text report* only;
   `raw_metadata` (used by exports and standardizers) keeps the complete,
   untruncated value. Also applied to the `IJMetadata` tag loop.
   `parse_ome_tiff_metadata()` and `parse_geotiff_metadata()`'s TIFF
   fallback inherit the fix for free since both call
   `parse_tiff_metadata()` internally.

3. **Data-loss risk: writing metadata to OME-TIFF (and GeoTIFF).**
   `_write_tiff_metadata()` rewrites a `.tif`/`.tiff` file from its pixel
   array plus a new `ImageDescription` string, discarding every other
   tag — safe for a plain TIFF, but the *Write Metadata to File* button
   was enabled for any `.tif`/`.tiff` regardless of format. For OME-TIFF,
   `ImageDescription` **is** the OME-XML (channel/plane/pixel-size
   structure); for GeoTIFF, georeferencing lives in separate tags
   (`ModelPixelScaleTag`/`ModelTiepointTag`/`GeoKeyDirectoryTag`) that
   also don't survive the rewrite. Either would have silently destroyed
   metadata the app has no way to reconstruct afterward. Fixed by adding
   `UNSAFE_TIFF_WRITE_FORMATS = {"GeoTIFF", "OME-TIFF"}` and
   `is_write_supported(file_path, format_name)` to
   `utils/metadata_writer.py`; `main.py` uses it to disable the button
   (with an explanatory tooltip, bilingual) and re-checks it inside
   `write_metadata()` as defense in depth against a stale button state
   after switching the format dropdown without reloading.

10 new tests across `tests/test_tiff_parser.py` and the new
`tests/test_metadata_writer_safety.py`. Verified interactively: reloaded
the same file as OME-TIFF (button correctly disabled, tooltip shown,
dropdown text no longer truncated, StripOffsets truncated) and as plain
TIFF (button correctly re-enabled).

## 2026-08-26 — Fix HAS_GPS_DATA false positive

- `utils/curation_flags.py::_has_gps()` flagged any file whose
  standardized metadata contained a GPS-named key, regardless of value.
  `standardizers/jpg_general_standardizer.py` always emits
  `GPSLatitude`/`GPSLongitude` keys (empty strings when the source has no
  GPS EXIF block), so every JPG was flagged `HAS_GPS_DATA` even with "No
  EXIF data found" in the Raw Metadata tab.
- Fixed `_has_gps()` to also require the matched value be non-empty
  (skips `None` and blank/whitespace-only strings).
- Added `test_no_gps_flag_when_keys_present_but_empty` and
  `..._but_none` to `tests/test_curation_flags.py` covering the exact
  false-positive shape.
- Verified interactively: a solid-color test JPG with no EXIF now shows
  "✔ OK — no issues detected" instead of the false `HAS_GPS_DATA` flag.

## 2026-08-26 — Expected-fields checking (D1)

- Added `metadata_profiles/required_fields_registry.py`:
  `REQUIRED_FIELDS_REGISTRY` declares, per format (TIFF, CZI, OME-TIFF,
  GeoTIFF, JPG, PNG, DICOM, FITS, LIF, NetCDF), the standardized fields a
  well-formed capture is expected to have. Keyed by format rather than
  application context, since JPG and PNG share the `General / EXIF`
  context but have unrelated field sets (EXIF/IPTC/XMP vs. PNG text
  chunks). HDF5 has no entry — its output is a dataset inventory, not a
  fixed scalar field set. `compute_missing_fields()` treats a field as
  missing if it's absent from the dict, `None`, or a blank/whitespace
  string.
- `main.py`: both `process_file()` (single file) and
  `FolderLoadWorker.run()` (batch) attach `_MissingFields` alongside the
  existing `_CurationFlags`/`_MD5Checksum`. `render_metadata()` shows any
  gaps in bold red at the top of the Recommended Fields tab (human
  labels via `format_label()`, not raw keys). `export_curation_report()`
  gained a `MissingFields` column (semicolon-joined).
- Added a `missing_fields_label` key to both `i18n/strings_en.py` and
  `strings_fr.py` so the red warning line stays bilingual.
- 8 new tests (`tests/test_required_fields.py`).
- Verified interactively: a JPG with no camera/date EXIF showed "⚠
  Missing required fields: Acquisition Date, Camera Make, Camera Model"
  in red, correctly using human-readable labels.

## 2026-08-26 — Bilingual EN/FR interface (C4)

- Added `i18n/strings_en.py` and `i18n/strings_fr.py`: flat `{key:
  template}` dicts covering every static UI string — window title,
  sidebar group titles, button labels, tooltips, tab titles, placeholder
  text, dialog titles, and every `QMessageBox` message. `i18n/__init__.py`
  exposes `tr(key, **kwargs)` (falls back to English, then the raw key —
  never crashes on a missing translation), `set_language()`,
  `get_language()`.
- Added a `Language: EN | FR` dropdown to the top bar. Switching it calls
  `MetadataViewer.retranslate_ui()`, which re-applies `tr()` to every
  persistent widget, and re-renders the currently displayed file (via a
  newly stored `self.current_display_text_report`) so the Curation tab's
  dynamically built summary and the "File: …" header update too, not just
  future loads.
- Deliberately out of scope: metadata field labels
  (`metadata_profiles/*_profile.py`) and standards-coverage text
  (`standards_registry.py`) — those describe the extracted data itself,
  live across ~10 separate profile files, and are a larger effort than
  covering UI chrome.
- `tests/test_i18n.py` (9 tests) asserts `strings_en.py` and
  `strings_fr.py` have identical key sets, so a key added to one and
  forgotten in the other fails a test instead of silently falling back to
  English in the French UI.
- Verified interactively: switched EN→FR→EN with a file loaded, confirmed
  every sidebar/tab/dialog string and the dynamic Curation summary
  translated correctly in both directions.

## 2026-08-26 — Grouped action sidebar

- Replaced the single horizontal row of action buttons (Load File through
  Verify Integrity) with a left-hand sidebar of titled `QGroupBox`
  sections: **File** (Load File, Load Folder), **Export** (Export as
  JSON/CSV, Export Curation Report), **Write-back** (Write Metadata to
  File, Save Sidecar JSON), **Integrity** (Save Checksums, Verify
  Integrity), **View** (Hide/Show Preview).
- No behavioral change — every button keeps its existing handler,
  tooltip, and enabled/disabled state logic; only the layout container
  changed, from `button_layout` (a `QHBoxLayout` inside `layout`) to
  `sidebar_widget` (a fixed-width `QVBoxLayout` of group boxes inside
  `content_layout`, alongside the thumbnail preview and tab widget).
- Verified interactively: sidebar renders with grouped titles, buttons
  enable correctly after loading a file, no regressions in the existing
  109-test suite.

## 2026-08-26 — Thumbnail preview panel (C3)

- Added `utils/thumbnail.py`: `generate_thumbnail_bytes()` rasterizes JPG,
  PNG, and TIFF (first page/frame for multi-page files) via Pillow and
  returns PNG-encoded bytes, kept Qt-free so it's unit-testable without a
  running `QApplication`. Returns `None` for non-rasterizable formats
  (DICOM, FITS, HDF5, NetCDF, LIF, CZI) and for corrupt/missing files.
- Added a collapsible preview panel to `main.py`: a fixed-size `QLabel`
  left of the tab widget shows the thumbnail (scaled, aspect-preserved)
  or, for formats Pillow can't rasterize, the file extension as a generic
  placeholder. A **Hide Preview** / **Show Preview** toggle button
  collapses the panel.
- While testing this feature interactively (per project convention —
  UI changes get exercised in the running app, not just unit tests),
  found and fixed a pre-existing bug: the Curation tab called
  `self.curation_display.setOpenLinks(False)`, but `setOpenLinks` belongs
  to `QTextBrowser`, not `QTextEdit` — every file load crashed the
  Curation tab render with `AttributeError`. Removed the call entirely
  (`QTextEdit` doesn't auto-navigate HTML links without extra wiring
  anyway, so nothing needed replacing it).
- 9 new tests (`tests/test_thumbnail.py`).

## 2026-08-25 — NetCDF / CF Conventions support (B3)

- Added `metadata_parsers/netcdf_parser.py` (via `netCDF4`),
  `standardizers/netcdf_remote_sensing_standardizer.py`, and
  `metadata_profiles/netcdf_remote_sensing_profile.py`.
- Extracts CF global attributes (`Conventions`, `institution`, `title`,
  `history`, `source`), the dimension inventory, and per-variable CF
  attributes (`units`, `long_name`, `standard_name`), detecting common
  coordinate variables (lat/lon/time/depth/level).
- Registered as a new `Remote Sensing (NetCDF)` context — kept separate
  from GeoTIFF's `Remote Sensing` context because NetCDF exposes spatial
  reference as coordinate variables rather than a fixed CRS/BoundingBox
  tag, so the field sets genuinely differ even though both target ISO
  19115.
- `.nc4` is now claimed by both `HDF5` and `NetCDF` in `FORMAT_REGISTRY`
  (NetCDF4 files are HDF5-backed) — same pattern as TIFF/OME-TIFF/GeoTIFF
  sharing `.tif`/`.tiff`; the format dropdown disambiguates. The HDF5
  parser still reports `.nc4` structurally (groups/datasets/compression)
  without CF semantics; the NetCDF parser is what interprets those.
- Unlike LIF, `netCDF4` can write files, so tests use real synthetic `.nc`
  fixtures rather than mocks — 8 new tests
  (`tests/test_netcdf_parser.py`).
- Added `netCDF4>=1.6` to `requirements.txt`.

## 2026-08-25 — Cross-session integrity verification (A4)

- Added `utils/integrity.py`: `compute_md5()`, `save_checksums()` /
  `load_checksums()` persist a `{filename: md5}` record as `checksums.json`
  in a batch's folder; `verify_checksums()` diffs a stored record against a
  current scan and classifies each file as `OK`, `MODIFIED`, `MISSING`, or
  `NEW`.
- Added **Save Checksums** and **Verify Integrity** buttons to `main.py`,
  enabled whenever a batch or single file is loaded. Verification results
  open in a scrollable dialog with per-status counts and a list of
  anomalies.
- This is distinct from the curation layer's `DUPLICATE` flag, which only
  compares files within a single loaded batch — `checksums.json` persists
  across sessions, so a curator can confirm a dataset wasn't altered
  between visits.
- 11 new tests (`tests/test_integrity.py`); full suite at 92 tests passing.

## 2026-08-25 — Sidecar JSON export (A3)

- Added `utils/sidecar.py`: `write_sidecar()` serializes standardized
  metadata to `<basename>.json` next to the source image (never touching
  the original file); `read_sidecar()` reads it back.
- Added **Save Sidecar JSON** button to `main.py`; prompts for
  confirmation before overwriting an existing sidecar.
- Matches the co-located-record convention used by QGIS, ArcGIS, and
  repository deposit workflows (FRDR, Archivematica).
- 8 new tests (`tests/test_sidecar.py`).

## 2026-08-25 — Leica LIF format support (B1)

- Added `metadata_parsers/lif_parser.py` (via `readlif`),
  `standardizers/lif_microscopy_standardizer.py`, and
  `metadata_profiles/lif_microscopy_profile.py`.
- Extracts per-series dimensions (X/Y/Z/T/M), channel count, pixel size
  (inverted from readlif's px/µm `scale`), bit depth per channel, and
  confocal acquisition settings (numerical aperture, magnification,
  objective, zoom, pinhole size) from the `ATLConfocalSettingDefinition`
  block. Mosaic tile count/position is reported when present.
- Registered as a new `Microscopy (Leica)` context in
  `profile_registry.py` and `standards_registry.py`, REMBI-aligned like
  the TIFF/CZI/OME-TIFF microscopy contexts.
- `readlif` has no write API, so tests mock the `LifFile`/`LifImage`
  objects for the happy path and use a real missing-file case for the
  error path — 9 new tests (`tests/test_lif_parser.py`).
- Added `readlif>=0.6.6` to `requirements.txt` (was missing after initial
  install).

## Earlier — Curation workflow, human-readable labels, tabbed UI

*(Reconstructed from commit history; predates this changelog.)*

- **Three-tab layout** (`Raw Metadata` / `Recommended Fields` / `Curation`)
  replacing the original two-panel view.
- **Human-readable labels with units** in the Recommended Fields tab via
  `metadata_profiles/profile_registry.py::format_label()`, falling back to
  the raw key name for anything not yet in a profile.
- **IPTC and XMP write support** for JPEG, extending
  `utils/metadata_writer.py` (previously EXIF-only) — IPTC via
  `iptcinfo3`, XMP via manual APP1 packet injection to avoid the
  Windows-hostile `libexempi` dependency of `python-xmp-toolkit`.
- **Curation report export** (`Export Curation Report` button): a
  dedicated CSV — one row per file, `CurationFlags` and technical columns
  only — compatible with `CUR_Res_CurationTools`'s report shape.
- **PNG format support**: `metadata_parsers/png_parser.py`,
  `standardizers/png_general_standardizer.py`, sharing the
  `General / EXIF` context with JPG.
- **HDF5 format support**: `metadata_parsers/hdf5_parser.py` reports
  group/dataset hierarchy, dtypes, compression filters, and root
  attributes; flags `EXTERNAL_LINK`, `PROPRIETARY_COMPRESSION`,
  `NOT_SELF_DESCRIBING` as curation risks specific to generic containers.
- **Curation flags module** (`utils/curation_flags.py`): `DUPLICATE`
  (MD5), `CORRUPT`, `HAS_GPS_DATA`, `DIMENSION_OUTLIER`, `LOSSY_TIFF`,
  adapted from `CUR_Res_CurationTools/Scripts/Inspect_Images_Script.R`.
- **JPEG-in-TIFF detection**: `tiff_parser.py` flags TIFF files using
  internal JPEG compression (Compression tag 6/7) as lossy, since this
  contradicts the archival-quality assumption usually made about TIFF.
- **Multi-format metadata support and disciplinary standards
  integration**: added DICOM (`Medical Imaging`, with patient-identifying
  fields intentionally excluded — see `dicom_parser.py`), FITS
  (`Astronomy`), OME-TIFF (`Microscopy (OME)`), GeoTIFF
  (`Remote Sensing`); introduced `metadata_profiles/standards_registry.py`
  to document, per context, what the app actually captures relative to
  the target standard (REMBI, ISO 19115, DICOM PS3.3, FITS) vs. what must
  be supplied separately.
- Initial functional app: TIFF and CZI microscopy metadata extraction,
  REMBI-aligned standardization, JSON/CSV export.

---

## How to add an entry

When a development session lands a feature (or the user confirms a task
as complete), add a new dated section at the top of this file — newest
first — summarizing:

- What was added/changed, in plain language (not a diff).
- Why, if the motivation isn't obvious from the description.
- New files created and their one-line purpose.
- Test count delta, if tests were added.

Keep entries scoped to what a curator or future contributor would want to
know — not every intermediate step taken to get there.
