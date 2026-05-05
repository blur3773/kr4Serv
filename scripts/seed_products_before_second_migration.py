from __future__ import annotations

import sys
from pathlib import Path

from sqlalchemy import create_engine, text

sys.path.append(str(Path(__file__).resolve().parents[1]))

from app.config import settings


def main() -> None:
    engine = create_engine(settings.database_url)
    with engine.begin() as conn:
        conn.execute(
            text(
                """
                INSERT INTO products (title, price, count)
                VALUES
                    (:title1, :price1, :count1),
                    (:title2, :price2, :count2)
                """
            ),
            {
                "title1": "Keyboard",
                "price1": 3500,
                "count1": 5,
                "title2": "Mouse",
                "price2": 1800,
                "count2": 9,
            },
        )
    print("Inserted 2 products into products table")


if __name__ == "__main__":
    main()
