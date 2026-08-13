import dlt

VOLUME_CSV = "/Volumes/cicd_with_vibe/diagnostics/diagnostics_data/lab_results.csv"


@dlt.table(name="lab_results")
def lab_results():
    return spark.read.format("csv").option("header", "true").load(VOLUME_CSV)
