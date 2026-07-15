import sqlite3

from models.sample import Sample


class SampleRepository:
    """samples 테이블에 대한 CRUD를 담당."""

    def __init__(self, conn: sqlite3.Connection):
        self._conn = conn

    def create(self, sample: Sample) -> None:
        self._conn.execute(
            "INSERT INTO samples (sample_id, name, avg_production_time, yield_rate, stock_quantity) "
            "VALUES (?, ?, ?, ?, ?)",
            (sample.sample_id, sample.name, sample.avg_production_time,
             sample.yield_rate, sample.stock_quantity),
        )
        self._conn.commit()

    def find_all(self) -> list[Sample]:
        rows = self._conn.execute("SELECT * FROM samples ORDER BY sample_id").fetchall()
        return [self._to_sample(row) for row in rows]

    def find_by_id(self, sample_id: str) -> Sample | None:
        row = self._conn.execute(
            "SELECT * FROM samples WHERE sample_id = ?", (sample_id,)
        ).fetchone()
        return self._to_sample(row) if row else None

    def update_stock(self, sample_id: str, stock_quantity: int) -> None:
        self._conn.execute(
            "UPDATE samples SET stock_quantity = ? WHERE sample_id = ?",
            (stock_quantity, sample_id),
        )
        self._conn.commit()

    def delete(self, sample_id: str) -> None:
        self._conn.execute("DELETE FROM samples WHERE sample_id = ?", (sample_id,))
        self._conn.commit()

    @staticmethod
    def _to_sample(row: sqlite3.Row) -> Sample:
        return Sample(
            sample_id=row["sample_id"],
            name=row["name"],
            avg_production_time=row["avg_production_time"],
            yield_rate=row["yield_rate"],
            stock_quantity=row["stock_quantity"],
        )
