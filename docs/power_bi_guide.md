# Power BI Reporting Guide

1. **Generate Data:**
   - Run EcoRoute.
   - Go to the **Dashboard** tab.
   - Click **Download CSV**.

2. **Import into Power BI Desktop:**
   - Open Power BI Desktop (Free).
   - Click **Get Data** -> **Text/CSV**.
   - Select `ecoroute_report.csv`.

3. **Create Visuals:**
   - **Card Visualization:** Drag `predicted_co2_kg` to fields. Set aggregation to `Sum`.
   - **Map:** Drag `origin` and `destination` to location fields.
   - **Pie Chart:** Legend = `vehicle_type`, Values = `predicted_co2_kg`.

4. **Refresh:**
   - When new data is downloaded, simply replace the CSV file and hit **Refresh** in Power BI.