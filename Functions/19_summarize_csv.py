import csv
from typing import Union


def summarize_csv(filename: str, column_name: str) -> Union[dict[str, Union[int, float]], dict[str, str]]:
    try:
        with open(filename, 'r', encoding="utf-8") as f:
            reader = csv.DictReader(f)
            # Validate the requested column exists in the CSV header
            if not reader.fieldnames or column_name not in reader.fieldnames:
                return {"ERROR": f"Missing {column_name} key"}

            sum_sales: float = 0.0
            count: int = 0
            for row in reader:
                value = row.get(column_name)
                if value is None or value == "":
                    continue
                try:
                    sum_sales += float(value)
                    count += 1
                except ValueError:
                    # Ignore non-numeric values as specified
                    continue

            if sum_sales.is_integer():
                result_sum: Union[int, float] = int(sum_sales)
            else:
                result_sum = round(sum_sales, 2) if isinstance(sum_sales, float) else sum_sales

            return {"sum": result_sum, "count": count}
    except FileNotFoundError:
        return {"ERROR": "File not found"}
    except Exception as e:
        return {"ERROR": str(e)}


print(summarize_csv("sales.csv", "quantity"))
