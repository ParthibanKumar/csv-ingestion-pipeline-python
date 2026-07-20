"""Load pipeline configuration and schema."""

from pathlib import Path
import yaml

SOURCE_DIR = Path("data/raw")
QUARANTINE_DIR = Path("data/quarantine")
SCHEMA_PATH = Path("config/sales_schema.yaml")

SOURCE_DIR.exists()      # True/False
SOURCE_DIR.glob("*.csv") # find matching files
SCHEMA_PATH.name         # 'sales_schema.yaml'


def load_schema(path: Path) -> dict:
    """Read a YAML schema file and return it as a dictionary."""
    with open(path) as f:
        return yaml.safe_load(f)


if __name__ == "__main__":
    schema = load_schema(SCHEMA_PATH)
    print(schema)
    print(SOURCE_DIR.exists())
    print(SCHEMA_PATH.name)
    print(list(SOURCE_DIR.glob("*.csv")))
