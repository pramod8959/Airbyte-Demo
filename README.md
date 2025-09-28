# Local Airbyte Demo - Complete Data Pipeline

This project demonstrates a complete data integration pipeline using:
- **JSON API** (data source)  
- **MySQL Database** (data warehouse)
- **ETL Pipeline** (automated data movement)
- **Airbyte** (production-grade data integration)

## 🚀 Quick Start

### 1. Start Core Services
```bash
docker-compose up -d
```

### 2. Run ETL Pipeline Demo
```bash
# Install Python dependencies
pip install -r requirements.txt

# Run the ETL pipeline
python etl_pipeline.py
```

### 3. View Results
- **Database Admin**: http://localhost:8080
- **JSON API**: http://localhost:3000  
- **Airbyte UI**: http://localhost:8000

## 🏗️ Architecture

```
JSON API (Port 3000) → [ETL Pipeline] → MySQL (Port 3306)
        ↓                     ↓                ↓
   Source Data         Data Processing    Analytics Ready
```

## 📊 Available Endpoints

### JSON API (Source)
- `GET /` - API overview
- `GET /orders` - Order data
- `GET /inventory` - Inventory data

### Database (Destination) 
- **Host**: localhost:3306
- **Database**: warehouse
- **User**: user / **Password**: pass

## 🔧 What Each Component Does

### 1. **JSON Server** 
- **Role**: Data source (simulates external API)
- **Contains**: E-commerce data (orders, inventory)
- **Real-world equivalent**: Shopify API, Stripe API, etc.

### 2. **MySQL Database**
- **Role**: Data warehouse for analytics
- **Purpose**: Store processed, analysis-ready data
- **Real-world equivalent**: Company data warehouse

### 3. **ETL Pipeline** (`etl_pipeline.py`)
- **Extract**: Pulls data from JSON API
- **Transform**: Validates and cleans data  
- **Load**: Inserts data into MySQL
- **Real-world equivalent**: What Airbyte automates

### 4. **Adminer**
- **Role**: Database management interface
- **Purpose**: View data, run queries, manage schema

## 🎯 Running with Production Airbyte

For production use, install Airbyte separately:

### Option 1: Airbyte Cloud (Easiest)
1. Sign up at https://cloud.airbyte.com
2. Create HTTP API source (http://your-server:3000)
3. Create MySQL destination 
4. Configure sync schedule

### Option 2: Self-Hosted Airbyte
```bash
# Download Airbyte
git clone https://github.com/airbytehq/airbyte.git
cd airbyte

# Start Airbyte
./run-ab-platform.sh

# Access at http://localhost:8000
```

### Configure Connectors in Airbyte:

#### Source Connector (HTTP API):
- **Connector**: HTTP API
- **URL**: `http://localhost:3000/orders`
- **Method**: GET

#### Destination Connector (MySQL):
- **Host**: `localhost`
- **Port**: `3306`
- **Database**: `warehouse`
- **Username**: `user`
- **Password**: `pass`

## 🔄 Data Flow

1. **Source**: JSON API provides real-time e-commerce data
2. **Pipeline**: ETL script (or Airbyte) moves and transforms data
3. **Destination**: MySQL stores the processed data
4. **Analytics**: Use Adminer, BI tools, or custom dashboards

## 📈 Use Cases

- **E-commerce Analytics**: Track sales, inventory, customer behavior
- **Business Intelligence**: Combine multiple data sources  
- **Data Warehousing**: Centralize data from various APIs
- **Real-time Dashboards**: Power live business metrics

## 🛠️ Customization

### Add New Data Sources:
1. Update `server.js` with new endpoints
2. Modify `etl_pipeline.py` to handle new data
3. Create corresponding MySQL tables

### Schedule Regular Syncs:
- **Cron job**: Run ETL script on schedule
- **Airbyte**: Built-in scheduling and monitoring
- **Kubernetes**: Deploy as scheduled jobs

## 🚨 Troubleshooting

### Services Not Starting:
```bash
docker-compose down
docker-compose up -d
```

### Database Connection Issues:
- Check MySQL is running: `docker-compose ps`
- Verify credentials in connection strings
- Ensure MySQL has finished initializing

### Python Dependencies:
```bash
pip install --upgrade -r requirements.txt
```

## 📝 Next Steps

1. **Run the demo** and explore the data flow
2. **Customize the data** in `dummy_data/amazon_dummy.json`  
3. **Add new tables** and modify the ETL pipeline
4. **Set up real Airbyte** for production use
5. **Connect BI tools** like Grafana, Tableau, or PowerBI

## 🤝 Real-World Applications

This setup simulates:
- **E-commerce platforms** syncing with data warehouses
- **SaaS applications** aggregating customer data
- **Financial systems** consolidating transaction data  
- **Marketing tools** combining campaign metrics

---

**🎉 You now have a complete data integration pipeline demo!**