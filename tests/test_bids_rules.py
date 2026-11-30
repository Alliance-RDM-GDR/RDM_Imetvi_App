# Rules checked against the BIDS specification (stable release 1.11.2).
from utils.bids import (
    dataset_description_suggestions, nifti_geometry_suggestions, sidecar_suggestions, zarr_bids_suggestions,
)


def codes(suggestions):
    return {s["Code"] for s in suggestions}


DD = {"Name": "x", "BIDSVersion": "1.11.2", "License": "CC0", "Authors": ["A"], "DatasetDOI": "doi:10.1/abc"}


def test_authors_not_needed_when_citation_file_exists():
    dd = {k: v for k, v in DD.items() if k != "Authors"}
    assert "BIDS_AUTHORS_MISSING" in codes(dataset_description_suggestions(dd))
    assert "BIDS_AUTHORS_MISSING" not in codes(dataset_description_suggestions(dd, has_citation=True))


def test_bare_doi_is_flagged_but_uri_forms_are_not():
    assert "BIDS_DOI_BARE" in codes(dataset_description_suggestions({**DD, "DatasetDOI": "10.1234/abc"}))
    for ok in ("doi:10.1234/abc", "https://doi.org/10.1234/abc"):
        assert "BIDS_DOI_BARE" not in codes(dataset_description_suggestions({**DD, "DatasetDOI": ok}))


def test_func_timing_accepts_volume_timing_instead_of_repetition_time():
    base = {"TaskName": "rest"}
    assert "BIDS_SIDECAR_REQUIRED_MISSING" in codes(sidecar_suggestions(base, "bold"))
    assert "BIDS_SIDECAR_REQUIRED_MISSING" not in codes(sidecar_suggestions({**base, "RepetitionTime": 2}, "bold"))
    assert "BIDS_SIDECAR_REQUIRED_MISSING" not in codes(sidecar_suggestions({**base, "VolumeTiming": [0, 2]}, "bold"))
    assert "BIDS_SIDECAR_REQUIRED_MISSING" in codes(sidecar_suggestions({"RepetitionTime": 2}, "bold"))


def test_dwi_phase_encoding_is_recommended_not_required():
    out = sidecar_suggestions({}, "dwi", has_bval_bvec=True)
    assert "BIDS_DWI_RECOMMENDED_MISSING" in codes(out)
    assert "BIDS_SIDECAR_REQUIRED_MISSING" not in codes(out)
    assert all(s["Flag"] is None for s in out if s["Code"] == "BIDS_DWI_RECOMMENDED_MISSING")


def test_deprecated_suffixes_are_reported():
    for suffix in ("FLASH", "PD", "T2star", "phase"):
        assert "BIDS_DEPRECATED_SUFFIX" in codes(sidecar_suggestions({"TaskName": "t", "RepetitionTime": 1}, suffix))
    assert "BIDS_DEPRECATED_SUFFIX" not in codes(sidecar_suggestions({}, "T2w"))


def test_microscopy_model_field_is_manufacturers_model_name():
    sc = {"PixelSize": [1, 1, 1], "PixelSizeUnits": "um", "Manufacturer": "M", "SoftwareVersions": "1",
          "Magnification": 4, "NumericalAperture": 0.1, "SampleEnvironment": "ex vivo"}
    flagged = lambda s: [x["Message"] for x in zarr_bids_suggestions(s, ["sample_id"], [{"Name": "c"}], True)
                         if x["Code"] == "REMBI_ACQUISITION_RECOMMENDED"]
    assert "ManufacturersModelName" in flagged(sc)[0]
    assert flagged({**sc, "ManufacturersModelName": "Ultra"}) == []
    assert flagged({**sc, "InstrumentModel": "legacy"}) == []  # older sidecars still count


def test_derived_from_alone_does_not_satisfy_biosample_information():
    out = zarr_bids_suggestions({"PixelSize": [1], "PixelSizeUnits": "um"},
                                ["sample_id", "participant_id", "sample_type", "derived_from"], [{"Name": "c"}], True)
    assert "REMBI_BIOSAMPLE_MISSING" in codes(out)


def test_nifti_unit_message_makes_no_false_bids_claim():
    msg = nifti_geometry_suggestions(1, 1, spatial_unit="unknown")[0]["Message"]
    assert "BIDS" not in msg


def test_deprecated_suffix_is_reported_even_without_a_sidecar():
    out = sidecar_suggestions(None, "T2star", sidecar_found=False)
    assert {"BIDS_NO_SIDECAR", "BIDS_DEPRECATED_SUFFIX"} <= codes(out)
