# Inventory Alerts Agent

A small Python script that flags stockout and overstock risk for each SKU and suggests reorder quantities. It uses fixed rules.

## Run

    pip install -r requirements.txt
    python inventory_alerts.py sample_inventory.csv

Results are printed and saved to `inventory_alerts.csv`.

## Input columns

`sku`, `current_stock`, `avg_daily_sales`, `lead_time_days`

## Limitations

Stock already on order is not considered. All sample data is made up.
