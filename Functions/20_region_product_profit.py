import json
import csv


def calculate_region_product_profit(json_filename: str, csv_filename: str, output_filename: str):
    try:
        with (open(json_filename, "r", encoding="utf-8") as r_jsonfile,
              open(csv_filename, "r", encoding="utf-8") as r_csvfile):
            orders = json.load(r_jsonfile)
            products = list(csv.DictReader(r_csvfile))

            all_regions = sorted({order['region'] for order in orders})
            if orders and products:
                # Build a lookup for unit cost per product
                unit_cost_by_product: dict[str, float] = {}
                for p in products:
                    unit_cost_by_product[p["product_id"]] = float(p["unit_cost"]) if p.get("unit_cost") not in (None, "") else 0.0

                # Aggregate profit per product per region: sum(amount - unit_cost) for each order
                profit_totals: dict[str, dict[str, float]] = {}
                for order in orders:
                    product_id = order["product_id"]
                    amount = float(order["amount"])
                    region = order["region"]
                    unit_cost = unit_cost_by_product[product_id]
                    profit = amount - unit_cost
                    region_totals = profit_totals.setdefault(product_id, {})
                    region_totals[region] = region_totals.get(region, 0.0) + profit

                region_product_profit = []
                for product in products:
                    product_id = product["product_id"]
                    totals_for_product = profit_totals.get(product_id, {})
                    for region in all_regions:
                        total_profit = totals_for_product.get(region, 0.0)
                        region_product_profit.append({
                            'region': region,
                            'product_id': product_id,
                            'name': product['name'],
                            'total_profit': total_profit,
                        })

                with open(output_filename, "w", encoding="utf-8", newline="") as output_file:
                    writer = csv.DictWriter(output_file, fieldnames=['region', 'product_id', 'name', 'total_profit'])
                    writer.writeheader()
                    writer.writerows(region_product_profit)
                    return {"Success": f"{output_filename} has been created successfully."}
            else:
                return {"Error": f"No data found in {json_filename} or {csv_filename}."}
    except FileNotFoundError:
        return {"Error": "File not found"}
    except PermissionError:
        return {"Error": "Permission denied"}
    except json.JSONDecodeError:
        return {"Error": "Invalid JSON decode"}
    except KeyError:
        return {"Error": "Missing 'product_id' or 'amount' or 'region' or 'unit_cost' key"}
    except ValueError:
        return {"Error": "Invalid 'amount' or 'unit_cost' value"}
    except Exception as e:
        return {"Error": str(e)}



if __name__ == "__main__":
    print(calculate_region_product_profit("orders.json", "products.csv", "region_product_profit.csv"))

