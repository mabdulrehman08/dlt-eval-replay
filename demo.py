"""Replay synthetic evaluation batches into a disposable DuckDB database."""
from pathlib import Path
from tempfile import TemporaryDirectory

import dlt


def replay(workspace: Path) -> dict[str, list]:
    pipeline = dlt.pipeline(
        pipeline_name="eval_replay",
        pipelines_dir=str(workspace / "pipelines"),
        destination=dlt.destinations.duckdb(str(workspace / "eval.duckdb")),
        dataset_name="evaluation",
    )
    initial = [
        {"sample_id": "a", "passed": False},
        {"sample_id": "b", "passed": True},
    ]
    correction = [{"sample_id": "a", "passed": True, "reviewed": True}]

    def load(rows):
        pipeline.run(
            rows,
            table_name="results",
            primary_key="sample_id",
            write_disposition="merge",
        ).raise_on_failed_jobs()

    def snapshot(columns):
        with pipeline.sql_client() as client:
            return client.execute_sql(
                f"SELECT {columns} FROM results ORDER BY sample_id"
            )

    load(initial)
    first = snapshot("sample_id, passed")
    load(initial)
    replayed = snapshot("sample_id, passed")
    load(correction)
    corrected = snapshot("sample_id, passed, reviewed")
    return {"initial": first, "replayed": replayed, "corrected": corrected}


if __name__ == "__main__":
    with TemporaryDirectory() as directory:
        for stage, rows in replay(Path(directory)).items():
            print(f"{stage}: {rows}")
