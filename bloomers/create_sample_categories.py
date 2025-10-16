#!/usr/bin/env python3
"""
Script to create sample categories for the Bloomers system
Run this in the Frappe bench console
"""

import frappe

def create_sample_categories():
    """Create sample categories for videos and events"""
    
    # Check if the doctype exists
    if not frappe.db.exists("DocType", "Bloomers Category"):
        print("❌ Bloomers Category doctype does not exist. Please install the app first.")
        return
    
    categories_data = [
        {
            "category_name": "General",
            "description": "General content",
            "color": "#007bff",
            "sort_order": 1,
            "is_active": 1
        },
        {
            "category_name": "School Activities",
            "description": "School activities",
            "color": "#28a745",
            "sort_order": 2,
            "is_active": 1
        },
        {
            "category_name": "Educational",
            "description": "Educational content",
            "color": "#17a2b8",
            "sort_order": 3,
            "is_active": 1
        },
        {
            "category_name": "Cultural Events",
            "description": "Cultural events",
            "color": "#ffc107",
            "sort_order": 4,
            "is_active": 1
        },
        {
            "category_name": "Sports",
            "description": "Sports activities",
            "color": "#dc3545",
            "sort_order": 5,
            "is_active": 1
        },
        {
            "category_name": "Arts & Crafts",
            "description": "Arts and crafts",
            "color": "#6f42c1",
            "sort_order": 6,
            "is_active": 1
        },
        {
            "category_name": "Music & Dance",
            "description": "Music and dance",
            "color": "#e83e8c",
            "sort_order": 7,
            "is_active": 1
        },
        {
            "category_name": "Parent Testimonials",
            "description": "Parent testimonials",
            "color": "#20c997",
            "sort_order": 8,
            "is_active": 1
        },
        {
            "category_name": "School Tours",
            "description": "School tours",
            "color": "#fd7e14",
            "sort_order": 9,
            "is_active": 1
        }
    ]
    
    created_count = 0
    skipped_count = 0
    
    for category_data in categories_data:
        try:
            # Check if category already exists
            if frappe.db.exists("Bloomers Category", {"category_name": category_data["category_name"]}):
                print(f"⏭️  Category '{category_data['category_name']}' already exists, skipping...")
                skipped_count += 1
                continue
            
            # Create the category
            category = frappe.new_doc("Bloomers Category")
            category.category_name = category_data["category_name"]
            category.description = category_data["description"]
            category.color = category_data["color"]
            category.sort_order = category_data["sort_order"]
            category.is_active = category_data["is_active"]
            
            # Save the category
            category.insert()
            print(f"✅ Created category: {category.category_name}")
            created_count += 1
            
        except Exception as e:
            print(f"❌ Error creating category '{category_data['category_name']}': {str(e)}")
    
    print(f"\n🎉 Category creation complete!")
    print(f"✅ Created: {created_count} categories")
    print(f"⏭️  Skipped: {skipped_count} categories (already exist)")
    print(f"\nYou can now:")
    print("1. Go to Bloomers Category list to see all categories")
    print("2. Edit categories to change colors, descriptions, or sort order")
    print("3. Use these categories when creating videos and events")
    print("4. Categories will appear in dropdowns for videos and events")

def main():
    """Main function to run the script"""
    print("🚀 Creating sample categories for Bloomers system...")
    create_sample_categories()

if __name__ == "__main__":
    main()
