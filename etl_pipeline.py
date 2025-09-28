#!/usr/bin/env python3
"""
Simple ETL Pipeline Demo
This script demonstrates the concept that Airbyte would automate.
It extracts data from the JSON API and loads it into MySQL.
"""

import requests
import pymysql
import json
from datetime import datetime

def extract_data_from_api():
    """Extract data from JSON API (Source)"""
    print("🔄 Extracting data from JSON API...")
    
    try:
        # Get orders data
        orders_response = requests.get('http://localhost:3000/orders')
        orders_data = orders_response.json()
        
        # Get inventory data  
        inventory_response = requests.get('http://localhost:3000/inventory')
        inventory_data = inventory_response.json()
        
        print(f"✅ Extracted {len(orders_data)} orders and {len(inventory_data)} inventory items")
        return orders_data, inventory_data
        
    except Exception as e:
        print(f"❌ Error extracting data: {e}")
        return None, None

def transform_data(orders, inventory):
    """Transform data (simple validation and type conversion)"""
    print("🔄 Transforming data...")
    
    # Transform orders
    transformed_orders = []
    for order in orders:
        # Convert ISO datetime to MySQL-compatible format
        iso_datetime = order['created_at']
        mysql_datetime = iso_datetime.replace('T', ' ').replace('Z', '')
        
        transformed_order = {
            'order_id': str(order['order_id']),
            'customer': str(order['customer']),
            'amount': float(order['amount']),
            'status': str(order['status']),
            'created_at': mysql_datetime
        }
        transformed_orders.append(transformed_order)
    
    # Transform inventory
    transformed_inventory = []
    for item in inventory:
        transformed_item = {
            'sku': str(item['sku']),
            'stock': int(item['stock']),
            'threshold': int(item['threshold'])
        }
        transformed_inventory.append(transformed_item)
    
    print("✅ Data transformation completed")
    return transformed_orders, transformed_inventory

def load_data_to_mysql(orders, inventory):
    """Load data into MySQL (Destination)"""
    print("🔄 Loading data into MySQL...")
    
    try:
        # Connect to MySQL
        connection = pymysql.connect(
            host='localhost',
            port=3306,
            user='user',
            password='pass',
            database='warehouse',
            charset='utf8mb4'
        )
        
        cursor = connection.cursor()
        
        # Create tables if they don't exist
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS orders (
                order_id VARCHAR(50) PRIMARY KEY,
                customer VARCHAR(100),
                amount DECIMAL(10,2),
                status VARCHAR(50),
                created_at DATETIME,
                synced_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)
        
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS inventory (
                sku VARCHAR(50) PRIMARY KEY,
                stock INT,
                threshold INT,
                synced_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)
        
        # Clear existing data (for demo purposes)
        cursor.execute("DELETE FROM orders")
        cursor.execute("DELETE FROM inventory")
        
        # Insert orders
        for order in orders:
            cursor.execute("""
                INSERT INTO orders (order_id, customer, amount, status, created_at)
                VALUES (%s, %s, %s, %s, %s)
            """, (
                order['order_id'],
                order['customer'], 
                order['amount'],
                order['status'],
                order['created_at']
            ))
        
        # Insert inventory
        for item in inventory:
            cursor.execute("""
                INSERT INTO inventory (sku, stock, threshold)
                VALUES (%s, %s, %s)
            """, (
                item['sku'],
                item['stock'],
                item['threshold']
            ))
        
        connection.commit()
        print(f"✅ Loaded {len(orders)} orders and {len(inventory)} inventory items into MySQL")
        
        # Show summary
        cursor.execute("SELECT COUNT(*) FROM orders")
        order_count = cursor.fetchone()[0]
        cursor.execute("SELECT COUNT(*) FROM inventory")
        inventory_count = cursor.fetchone()[0]
        print(f"📊 Database now contains: {order_count} orders, {inventory_count} inventory items")
        
        connection.close()
        
    except Exception as e:
        print(f"❌ Error loading data to MySQL: {e}")

def run_etl_pipeline():
    """Run the complete ETL pipeline"""
    print("🚀 Starting ETL Pipeline Demo")
    print("=" * 50)
    
    # Extract
    orders, inventory = extract_data_from_api()
    if not orders or not inventory:
        print("❌ Pipeline failed at extraction stage")
        return
    
    # Transform  
    transformed_orders, transformed_inventory = transform_data(orders, inventory)
    
    # Load
    load_data_to_mysql(transformed_orders, transformed_inventory)
    
    print("=" * 50)
    print("🎉 ETL Pipeline completed successfully!")
    print("\n📋 What just happened:")
    print("1. 🔗 Connected to JSON API (http://localhost:3000)")
    print("2. 📥 Extracted orders and inventory data")
    print("3. 🔄 Transformed data (validation, type conversion)")
    print("4. 🗄️  Loaded data into MySQL warehouse")
    print("5. ✅ Data is now available for analytics!")
    print("\n🔍 Check your data:")
    print("- Adminer: http://localhost:8080")
    print("- JSON API: http://localhost:3000")

if __name__ == "__main__":
    run_etl_pipeline()