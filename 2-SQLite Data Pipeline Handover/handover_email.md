Assalamu alaikum Leila,

The document metadata pipeline (pipeline_code.ipynb) is complete, and clean_export.csv is ready for your analytics tools.

Pipeline Summary: Parsed the raw metadata feed into dictionaries:
- 24 valid records stored in bayan_metadata.db.
- 2 malformed rows skipped.
- 11 active records exported to clean_export.csv with standard comma-separated columns (id, language, status, word_count) and no trailing blank lines.

Error Handling & Lock Prevention: All database and export operations run inside a try / except block to catch and log errors without crashing, followed by a finally block that always closes the cursor and connection—even if an exception occurs—so the database is never left locked.

Let me know if your team needs any adjustments to the export.

Best regards,
Muhammed