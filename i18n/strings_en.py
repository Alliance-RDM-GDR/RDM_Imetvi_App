# i18n/strings_en.py
#
# English UI strings. Keys are grouped by where they appear in main.py.
# Placeholders use str.format() syntax, e.g. "{filename}".

STRINGS_EN = {
    # --- Window / top bar ---
    "window_title": "Image Metadata Viewer",
    "label_select_format": "Select Format:",
    "label_select_application": "Select Application:",
    "btn_standards_info": "Metadata Standard Info",
    "tooltip_standards_info": "Show which metadata standard the selected application targets, what this app captures from the file, and what must be supplied separately.",
    "label_select_file": "Select File:",
    "label_language": "Language:",

    # --- Recommended Fields rendering ---
    "render_channel_line": "  - Channel {idx}: {name}",
    "render_channel_exc": "  |  Exc: {v} nm",
    "render_channel_em": "  |  Em: {v} nm",
    "render_channel_exp": "  |  Exp: {v} sec",
    "render_dims": "Dims:",
    "render_type": "Type:",
    "render_compression": "Compression:",
    "render_no_standard_name": "no standard_name (not CF-mapped)",
    "render_shape": "shape:",

    # --- Sidebar: File ---
    "group_file": "File",
    "btn_load_file": "Load File",
    "tooltip_load_file": "Open a single image file and display its metadata.",
    "btn_load_folder": "Load Folder",
    "tooltip_load_folder": "Load every supported file in a folder for batch processing. A BIDS dataset root is searched recursively; an OME-Zarr (.zarr) folder can be selected directly.",
    "btn_load_zarr": "Load OME-Zarr Folder",
    "tooltip_load_zarr": "Open an OME-Zarr image (a .zarr folder) and display its metadata. Uncompressed BIDS .tar archives open with Load File.",
    "dialog_select_zarr": "Select an OME-Zarr folder",

    # --- Sidebar: Export ---
    "group_export": "Export",
    "btn_export_json": "Export as JSON",
    "tooltip_export_json": "Export the currently displayed file's metadata as a .json file.",
    "btn_export_csv": "Export as CSV",
    "tooltip_export_csv": "Export the currently displayed file's metadata as a .csv file.",
    "btn_export_curation": "Export Curation Report",
    "tooltip_export_curation": "Export a summary table (one row per loaded file) of curation flags, checksums, and reference standards.",
    "btn_batch_compliance": "Batch Compliance Summary",
    "tooltip_batch_compliance": "Aggregates missing-field and curation-flag counts across all loaded files — how ready is this dataset overall?",

    # --- Sidebar: Write-back ---
    "group_write": "Write-back",
    "btn_write_metadata": "Write Metadata to File",
    "tooltip_write_metadata": "Write the standardized metadata back into the file's own metadata fields. Overwrites the file.",
    "btn_save_sidecar": "Save Sidecar JSON",
    "tooltip_save_sidecar": "Save metadata as a .json file beside the image (same folder, same base name).",

    # --- Sidebar: Integrity ---
    "group_integrity": "Integrity",
    "btn_save_checksums": "Save Checksums",
    "tooltip_save_checksums": "Write checksums.json for the loaded files' folder, for later integrity checks.",
    "btn_verify_integrity": "Verify Integrity",
    "tooltip_verify_integrity": "Compare current file checksums against a saved checksums.json.",
    "btn_verify_manifest": "Verify Manifest",
    "tooltip_verify_manifest": "Check a dataset against its MANIFEST.sha256: compare its file list with the folder, then optionally verify every SHA-256 checksum.",

    # --- Sidebar: View ---
    "group_view": "View",
    "btn_hide_preview": "Hide Preview",
    "btn_show_preview": "Show Preview",
    "tooltip_toggle_preview": "Show or hide the thumbnail preview panel.",
    "label_no_preview": "No Preview",

    # --- Tabs ---
    "tab_raw_metadata": "Raw Metadata",
    "tab_recommended_fields": "Recommended Fields",
    "tab_curation": "Curation",
    "placeholder_raw_metadata": "Raw metadata will appear here",
    "placeholder_curation": "Curation flags and integrity info will appear here",

    # --- Standards info dialog ---
    "dialog_title_metadata_standard": "Metadata Standard — {context}",
    "text_no_standards_doc": "No standards documentation is registered for '{context}' yet.",
    "text_covers": "What this app extracts for this standard:",
    "text_not_covered": "Not covered by file metadata (must be supplied separately):",
    "btn_close": "Close",

    # --- File / folder dialogs ---
    "dialog_select_file": "Select File",
    "dialog_select_folder": "Select Folder",
    "msg_no_files_found_title": "No Files Found",
    "msg_no_files_found_text": "No supported image files were found in this folder.",

    # --- Batch loading progress ---
    "progress_loading_files": "Loading files...",
    "progress_cancel": "Cancel",
    "progress_batch_loading_title": "Batch Loading",
    "progress_processing": "Processing {filename} ({current}/{total})",
    "progress_checksums": "Checking duplicates and integrity ({current}/{total})…",
    "ui_standards_btn": "Standards",
    "ui_standards_tip": "Links to the metadata standards this app follows",
    "ui_standards_title": "Metadata standards and references",
    "ui_standards_reference": "Reference standard:",
    "ui_standards_intro": "Official references for each context. The current one is listed first.",
    "ui_standards_current": "current context",
    "ui_status_loading": "Reading {n} files… this can take a while for large folders.",

    # --- Metadata editor dialog ---
    "dialog_title_edit_metadata": "Edit Metadata Before Writing",
    "text_edit_metadata_note": (
        "Edit the values below, then click Save to write them into the file. "
        "Fields with multiple sub-values (shown greyed out) are structured "
        "and not editable here."
    ),

    # --- Write metadata ---
    "dialog_title_write_metadata": "Write Metadata to File",
    "confirm_overwrite_metadata": "This will overwrite metadata in:\n{path}\n\nThis action cannot be undone. Continue?",
    "msg_write_metadata_success": "Metadata written to file successfully.",
    "msg_write_metadata_failed": "Failed to write metadata: {error}",
    "tooltip_write_metadata_unsafe": (
        "Writing is disabled for this format: it would overwrite structural "
        "metadata (OME-XML channel/plane structure, or GeoTIFF "
        "georeferencing) that cannot be reconstructed from the pixel data."
    ),
    "msg_write_unsafe_format": (
        "Writing metadata to this format is disabled because it would "
        "overwrite structural metadata (OME-XML or GeoTIFF georeferencing) "
        "that cannot be recovered afterward."
    ),

    # --- Curation report export ---
    "dialog_save_curation_report": "Save Curation Report",
    "msg_curation_report_success": "Curation report saved successfully.",
    "msg_curation_report_failed": "Failed to save curation report: {error}",

    # --- Integrity ---
    "msg_checksums_success": "Checksums saved for {count} file(s):\n{path}",
    "msg_checksums_failed": "Failed to save checksums: {error}",
    "msg_no_checksums_title": "No Checksums Found",
    "msg_no_checksums_text": "No checksums.json found in this folder.\nUse 'Save Checksums' first to create a baseline.",
    "dialog_title_integrity_result": "Integrity Verification Result",

    # --- Dataset manifest (MANIFEST.sha256) ---
    "dialog_select_manifest": "Select MANIFEST.sha256",
    "msg_manifest_unreadable": "Could not read the manifest: {error}",
    "msg_manifest_empty_title": "Empty Manifest",
    "msg_manifest_empty_text": "No valid '<sha256>  <path>' lines were found in this file.",
    "progress_manifest_title": "Manifest Verification",
    "progress_manifest_scanning": "Comparing the manifest with the folder...",
    "progress_manifest_hashing": "Hashing {filename} ({current}/{total})\n{done} of {size}",
    "dialog_title_manifest_coverage": "Manifest Coverage",
    "dialog_title_manifest_result": "Manifest Verification Result",
    "btn_manifest_verify_checksums": "Verify Checksums ({size})",
    "manifest_coverage_summary": "Listed in manifest: {listed}   On disk: {on_disk}   Not listed: {unlisted}   Missing: {missing}",
    "manifest_bad_lines": "{count} manifest line(s) could not be read (first: line {line}).",
    "manifest_checksum_hint": "Checksums have not been verified. Verifying reads {size} and may take a long time; it can be cancelled.",
    "manifest_checksum_summary": "OK: {ok}   Modified: {modified}   Missing: {missing}   Unreadable: {unreadable}   Unsafe path: {unsafe}",
    "manifest_cancelled": "Cancelled: only {done} of {total} file(s) were checked.",
    "manifest_all_ok": "Every checked file matches its recorded SHA-256.",
    "manifest_section_unlisted": "On disk but not listed in the manifest:",
    "manifest_section_missing": "Listed in the manifest but not on disk:",
    "manifest_section_problems": "Checksum problems:",
    "manifest_more": "... and {count} more",
    "manifest_error": "Manifest verification failed: {error}",

    # --- Sidecar ---
    "dialog_title_save_sidecar": "Save Sidecar JSON",
    "confirm_overwrite_sidecar": "A sidecar file already exists:\n{path}\n\nOverwrite it?",
    "msg_sidecar_success": "Sidecar saved:\n{path}",
    "msg_sidecar_failed": "Failed to save sidecar: {error}",

    # --- JSON / CSV export ---
    "dialog_save_json": "Save JSON",
    "msg_json_success": "JSON file saved successfully.",
    "msg_json_failed": "Failed to save JSON: {error}",
    "dialog_save_csv": "Save CSV",
    "msg_csv_success": "CSV file saved successfully.",
    "msg_csv_failed": "Failed to save CSV: {error}",

    # --- Sidebar: LiDAR ---
    "group_lidar": "LiDAR",
    "btn_analyze_las": "Analyze Point Classification",
    "tooltip_analyze_las": "Reads the full point records (not just the header) to report classification breakdown, scan angle range, GPS time range, and flight-line count. Slower than the normal load — LAS/LAZ only.",

    # --- LAS point-data analysis dialog ---
    "dialog_title_las_analysis": "LAS/LAZ Point Analysis",
    "las_analysis_header": "Point Analysis — {filename}",
    "las_classification_header": "Point classification breakdown:",
    "las_scan_angle_range": "Scan angle range: {min:.1f}° to {max:.1f}°",
    "las_gps_time_range": "GPS time range: {min:.3f} to {max:.3f} ({type})",
    "las_gps_time_unavailable": "GPS time: not stored by this point format.",
    "las_flight_line_count": "Flight lines (distinct point source IDs): {count}",
    "las_sensor_note": (
        "Note: sensor model and flying height are not stored anywhere in a "
        "LAS/LAZ file (header or point records) — those live in external "
        "flight/mission log documentation, not in the point cloud itself."
    ),

    # --- Batch compliance summary dialog ---
    "dialog_title_batch_compliance": "Batch Compliance Summary",
    "compliance_summary_header": "{compliant} / {total} files fully compliant (no missing required fields, no curation flags)",
    "compliance_missing_fields_header": "Missing required fields, by frequency:",
    "compliance_curation_flags_header": "Curation flags, by frequency:",
    "compliance_files_count": "{count} file(s)",
    "compliance_all_clear": "All files are fully compliant — no missing required fields or curation flags.",

    # --- Generic dialog titles ---
    "msg_success_title": "Success",
    "msg_error_title": "Error",

    # --- Metadata display content ---
    "label_file": "File:",
    "text_metadata_extraction_failed": "Metadata extraction failed.",
    "text_error_prefix": "Error: {error}",

    # --- Recommended Fields tab: missing required fields ---
    "missing_fields_label": "Missing required fields:",
    "suggestions_title": "Standards suggestions",

    # --- Curation tab rendering ---
    "curation_summary_title": "Curation Summary — {filename}",
    "curation_flags_label": "Flags:",
    "curation_ok_text": "OK — no issues detected",
    "curation_md5_label": "MD5 Checksum:",
    "curation_compression_warning_label": "Compression Warning:",
    "curation_standard_label": "Metadata Standard:",
    "curation_reference_label": "Reference:",
    "ui_detected": "Detected: {format} · {context}",
    "ui_detected_none": "No file loaded",
    "ui_change_format": "Change format / context…",
    "ui_show_empty_fields": "Show empty fields",
    "ui_search_fields": "Search fields…  (Ctrl+F)",
    "ui_filter_files": "Filter files…",
    "ui_filter_all": "All files",
    "ui_filter_flagged": "With flags",
    "ui_filter_ok": "No issues",
    "ui_filter_missing": "Missing required fields",
    "ui_col_file": "File",
    "ui_col_flags": "Flags",
    "ui_files_summary": "{n} files · {flagged} with flags · {missing} with missing required fields",
    "ui_strip_ok": "No issues detected",
    "ui_strip_flags": "Curation flags: {n}",
    "ui_strip_suggestions": "Suggestions: {n}",
    "ui_strip_missing": "Missing required fields: {n}",
    "ui_strip_tip": "Click to see the details",
    "ui_field_missing_value": "missing",
    "ui_no_match": "No field matches \"{text}\".",
    "ui_status_ready": "Ready. Drop a file or folder here, or use Load File (Ctrl+O) or Load Folder (Ctrl+Shift+O).",
    "ui_status_loaded_file": "Loaded {name}",
    "ui_status_loaded_folder": "Loaded {n} files from {folder} · {flagged} with flags",
    "ui_status_skipped": " · {n} file(s) of other formats skipped",
    "ui_status_unsupported": "Unsupported file type: {name}",
    "ui_status_failed": "Could not read {name}",
    "ui_status_errors": " · {n} could not be read",
    "msg_load_failed_title": "No files could be read",
    "msg_load_failed_text": "None of the {n} files could be read.\n\nFirst error:\n{error}",
    "ui_welcome": "Drop a file or folder here, or use Load File (Ctrl+O) or Load Folder (Ctrl+Shift+O).\n\nSupported: TIFF, OME-TIFF, GeoTIFF, JPG, PNG, CZI, LIF, DICOM, FITS, HDF5, NetCDF, LAS/LAZ, NIfTI, OME-Zarr, Scanco AIM, cryo-EM (MRC, EER), EyeLink ASC, Shapefile and GeoJSON.",
    "placeholder_recommended_fields": "Recommended / standardized fields will appear here",
}
