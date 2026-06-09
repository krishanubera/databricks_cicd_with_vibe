import dlt

CATALOG = "cicd_with_vibe"
SCHEMA = "diagnostics"
LAB_RESULTS_PATH = f"/Volumes/{CATALOG}/{SCHEMA}/diagnostics_data/lab_results.csv"


@dlt.table(name=f"{CATALOG}.{SCHEMA}.lab_results")
def lab_results():
    return (
        spark.read.format("csv")
        .option("header", "true")
        .option("inferSchema", "true")
        .load(LAB_RESULTS_PATH)
    )
