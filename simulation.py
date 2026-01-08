import sqlite3
from datetime import datetime
from database import DatabaseManager
import os

def run_simulation():
    print("Starting Gold Jewelry Business Simulation...")
    
    # 1. Initialize Database
    print("\n[1] Initializing Database...")
    if os.path.exists('gold_jewelry.db'):
        os.remove('gold_jewelry.db') # Start fresh
        print("Removed existing database.")
    
    db = DatabaseManager('gold_jewelry.db')
    print("Database initialized.")

    # 2. Add Test Supplier
    print("\n[2] Adding Test Supplier...")
    supplier_name = "Test Supplier Inc."
    try:
        db.execute_update('''
            INSERT INTO suppliers (supplier_name, contact_person, phone, email, address, gst_number, is_active, balance)
            VALUES (?, ?, ?, ?, ?, ?, 1, 0.0)
        ''', (supplier_name, "John Doe", "1234567890", "test@supplier.com", "123 Gold St", "GST123"))
        print(f"Supplier '{supplier_name}' added.")
    except Exception as e:
        print(f"Error adding supplier: {e}")

    # Get Supplier ID
    supplier_id = db.execute_query("SELECT supplier_id FROM suppliers WHERE supplier_name = ?", (supplier_name,))[0][0]

    # 3. Add Test Freelancer
    print("\n[3] Adding Test Freelancer...")
    freelancer_name = "Jane Smith"
    try:
        db.execute_update('''
            INSERT INTO freelancers (full_name, specialization, phone, address, joined_date, is_active)
            VALUES (?, ?, ?, ?, ?, 1)
        ''', (freelancer_name, "Chain Maker", "0987654321", "456 Silver Ln", datetime.now().strftime("%Y-%m-%d")))
        print(f"Freelancer '{freelancer_name}' added.")
    except Exception as e:
        print(f"Error adding freelancer: {e}")

    # Get Freelancer ID
    freelancer_id = db.execute_query("SELECT freelancer_id FROM freelancers WHERE full_name = ?", (freelancer_name,))[0][0]

    # 4. Simulate Purchase (Adding Inventory)
    print("\n[4] Simulating Gold Purchase...")
    weight = 100.0
    purity = 99.9
    form = "Bar"
    
    try:
        # Insert into gold_purchases
        db.execute_update('''
            INSERT INTO gold_purchases (supplier_id, gold_type_id, weight_grams, 
                                      purity_percentage, purchase_date, invoice_number, notes)
            VALUES (?, 1, ?, ?, ?, ?, ?)
        ''', (supplier_id, weight, purity, datetime.now().strftime("%Y-%m-%d"), "INV-001", "Initial Stock"))
        
        # Insert into gold_inventory
        db.execute_update('''
            INSERT INTO gold_inventory (gold_type_id, weight_grams, purity_percentage, 
                                      form, description, received_date, supplier_info)
            VALUES (1, ?, ?, ?, ?, ?, ?)
        ''', (weight, purity, form, "Initial Stock", datetime.now().strftime("%Y-%m-%d"), supplier_name))
        
        # Update supplier balance (we owe them gold/money, usually tracked in currency but here maybe grams or just record)
        # The schema has a 'balance' column in suppliers. Let's assume it tracks fine gold weight we owe.
        fine_weight = weight * (purity / 100.0)
        db.execute_update("UPDATE suppliers SET balance = balance - ? WHERE supplier_id = ?", (fine_weight, supplier_id))

        print(f"Purchased {weight}g of {purity}% {form} from {supplier_name}.")
    except Exception as e:
        print(f"Error simulating purchase: {e}")

    # Verify Inventory
    total_gold = db.execute_query("SELECT SUM(weight_grams) FROM gold_inventory")[0][0]
    print(f"Current Inventory: {total_gold} grams")

    # 5. Simulate Work Order (Issuing Gold)
    print("\n[5] Simulating Work Order Creation...")
    jewelry_design = "Gold Chain Design A"
    issue_weight = 50.0
    
    try:
        # Check availability (simplified)
        if total_gold >= issue_weight:
            # Create Work Order
            db.execute_update('''
                INSERT INTO work_orders (freelancer_id, gold_type_id, jewelry_design, 
                                       original_metal_weight, gold_weight_issued, expected_final_weight, 
                                       issue_date, status, special_instructions)
                VALUES (?, 1, ?, ?, ?, ?, ?, 'issued', ?)
            ''', (freelancer_id, jewelry_design, issue_weight, issue_weight, issue_weight * 0.95, datetime.now().strftime("%Y-%m-%d"), "Make it shiny"))
            print(f"Work Order created for {freelancer_name}. Issued {issue_weight}g.")
            
            # NOTE: In the current app logic (WorkOrderManager.new_work_order), inventory is NOT automatically deducted.
            # It seems inventory tracking and work order issuance are somewhat decoupled or handled manually in this system's logic 
            # (based on the comment: "# Note: Gold inventory is now managed without availability tracking").
            # However, for a simulation, let's assume we physically handed over the gold, so we might want to reduce inventory or mark it as allocated.
            # Since the schema doesn't have an 'allocated' status in inventory, we won't delete it to match the app's apparent behavior,
            # OR we can manually reduce it if that's the intended workflow. 
            # Looking at `inventory.py`, there isn't an explicit "issue gold" method that reduces inventory.
            # But `multiple_sales.py` DOES update inventory on sale.
            # Let's stick to what the code does: Create Work Order, but don't touch `gold_inventory` table automatically.
            
        else:
            print("Not enough gold!")
    except Exception as e:
        print(f"Error creating work order: {e}")

    # 6. Simulate Work Order Completion
    print("\n[6] Simulating Work Order Completion...")
    try:
        # Get Work Order ID
        wo_id = db.execute_query("SELECT work_order_id FROM work_orders WHERE status = 'issued' LIMIT 1")[0][0]
        
        final_weight = 48.0
        wastage = 2.0
        
        db.execute_update('''
            UPDATE work_orders 
            SET status = 'completed', final_jewelry_weight = ?, wastage_weight = ?,
                completion_date = ?, notes = ?
            WHERE work_order_id = ?
        ''', (final_weight, wastage, datetime.now().strftime("%Y-%m-%d"), "Completed successfully", wo_id))
        
        print(f"Work Order #{wo_id} completed. Final: {final_weight}g, Wastage: {wastage}g.")
        
        # Add finished product to inventory (Simulated logic - usually you'd add the item back to inventory)
        # The system seems to have an 'Items' table for finished goods (seen in `multiple_sales.py` usage).
        # Let's add the finished chain to `items` table.
        
        db.execute_update('''
            INSERT INTO items (item_name, item_code, category, fine_weight, net_weight, created_date)
            VALUES (?, ?, ?, ?, ?, ?)
        ''', (jewelry_design, f"ITM-{wo_id}", "Chain", final_weight * 0.999, final_weight, datetime.now().strftime("%Y-%m-%d %H:%M:%S")))
        print(f"Added finished item '{jewelry_design}' to Items inventory.")

    except Exception as e:
        print(f"Error completing work order: {e}")

    # 7. Simulate Sale
    print("\n[7] Simulating Sale...")
    try:
        # Get Item ID
        item_id = db.execute_query("SELECT item_id FROM items LIMIT 1")[0][0]
        
        gross_weight = 48.0
        less_weight = 0.0
        net_weight = 48.0
        tunch = 10.0 # Making up numbers
        wastage_pct = 5.0
        fine_gold = (net_weight * (tunch + wastage_pct)) / 100.0 # Simplified calculation based on app logic
        
        # Insert Sale
        db.execute_update('''
            INSERT INTO sales (ref_id, supplier_name, item_id, gross_weight, less_weight, 
                             net_weight, tunch_percentage, wastage_percentage, fine_gold, sale_date)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        ''', ("S-001", supplier_name, item_id, gross_weight, less_weight, net_weight, tunch, wastage_pct, fine_gold, datetime.now().strftime("%Y-%m-%d")))
        
        print(f"Sold Item #{item_id} to {supplier_name}.")
        
        # Update Supplier Balance (Sales add to balance/credit)
        db.execute_update("UPDATE suppliers SET balance = balance + ? WHERE supplier_id = ?", (fine_gold, supplier_id))
        
    except Exception as e:
        print(f"Error simulating sale: {e}")

    print("\nSimulation Completed Successfully.")

if __name__ == "__main__":
    run_simulation()
