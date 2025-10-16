#!/usr/bin/env python3
"""
Migration script to help transition from Select field categories to Link field categories
Run this in the Frappe bench console after creating the sample categories
"""

import frappe

def migrate_video_categories():
    """Migrate video categories from Select field to Link field"""
    
    print("🔄 Migrating video categories...")
    
    # Mapping of old select values to new category names
    category_mapping = {
        "General": "General",
        "School Activities": "School Activities", 
        "Educational": "Educational",
        "Cultural Events": "Cultural Events",
        "Sports": "Sports",
        "Arts & Crafts": "Arts & Crafts",
        "Music & Dance": "Music & Dance",
        "Parent Testimonials": "Parent Testimonials",
        "School Tours": "School Tours"
    }
    
    # Get all videos that have the old category field
    videos = frappe.get_all("Bloomers Videos", 
                           fields=["name", "category"], 
                           filters={"category": ["!=", ""]})
    
    migrated_count = 0
    error_count = 0
    
    for video in videos:
        try:
            old_category = video.category
            
            # Find the corresponding new category
            if old_category in category_mapping:
                new_category_name = category_mapping[old_category]
                
                # Get the new category document
                new_category = frappe.get_doc("Bloomers Category", {"category_name": new_category_name})
                
                # Update the video
                video_doc = frappe.get_doc("Bloomers Videos", video.name)
                video_doc.category = new_category.name
                video_doc.save()
                
                print(f"✅ Migrated video '{video.name}': {old_category} → {new_category_name}")
                migrated_count += 1
            else:
                print(f"⚠️  Unknown category '{old_category}' for video '{video.name}', setting to General")
                general_category = frappe.get_doc("Bloomers Category", {"category_name": "General"})
                video_doc = frappe.get_doc("Bloomers Videos", video.name)
                video_doc.category = general_category.name
                video_doc.save()
                migrated_count += 1
                
        except Exception as e:
            print(f"❌ Error migrating video '{video.name}': {str(e)}")
            error_count += 1
    
    print(f"\n📊 Video migration complete!")
    print(f"✅ Migrated: {migrated_count} videos")
    print(f"❌ Errors: {error_count} videos")

def migrate_photo_gallery_categories():
    """Migrate photo gallery categories from Select field to Link field"""
    
    print("\n🔄 Migrating photo gallery categories...")
    
    # Mapping of old select values to new category names
    # These are the original photo gallery categories
    photo_category_mapping = {
        "School Events": "Cultural Events",
        "Sports Day": "Sports", 
        "Annual Day": "Cultural Events",
        "Cultural Fest": "Cultural Events",
        "Science Fair": "Educational",
        "Field Trips": "School Activities",
        "Class Activities": "School Activities",
        "Award Ceremonies": "School Activities",
        "Guest Lectures": "Educational",
        "Workshops": "Educational"
    }
    
    # Get all photo gallery items that have the old category field
    photos = frappe.get_all("Bloomers Photo Gallery", 
                           fields=["name", "category"], 
                           filters={"category": ["!=", ""]})
    
    migrated_count = 0
    error_count = 0
    
    for photo in photos:
        try:
            old_category = photo.category
            
            # Find the corresponding new category
            if old_category in photo_category_mapping:
                new_category_name = photo_category_mapping[old_category]
                
                # Get the new category document
                new_category = frappe.get_doc("Bloomers Category", {"category_name": new_category_name})
                
                # Update the photo
                photo_doc = frappe.get_doc("Bloomers Photo Gallery", photo.name)
                photo_doc.category = new_category.name
                photo_doc.save()
                
                print(f"✅ Migrated photo '{photo.name}': {old_category} → {new_category_name}")
                migrated_count += 1
            else:
                print(f"⚠️  Unknown category '{old_category}' for photo '{photo.name}', setting to General")
                general_category = frappe.get_doc("Bloomers Category", {"category_name": "General"})
                photo_doc = frappe.get_doc("Bloomers Photo Gallery", photo.name)
                photo_doc.category = general_category.name
                photo_doc.save()
                migrated_count += 1
                
        except Exception as e:
            print(f"❌ Error migrating photo '{photo.name}': {str(e)}")
            error_count += 1
    
    print(f"\n📊 Photo gallery migration complete!")
    print(f"✅ Migrated: {migrated_count} photos")
    print(f"❌ Errors: {error_count} photos")

def migrate_event_categories():
    """Migrate event categories (if they exist)"""
    
    print("\n🔄 Checking for event categories to migrate...")
    
    # Check if events have category field and any data
    events = frappe.get_all("Bloomers Events", 
                           fields=["name", "category"], 
                           filters={"category": ["!=", ""]})
    
    if not events:
        print("ℹ️  No event categories to migrate")
        return
    
    print(f"Found {len(events)} events with categories to migrate")
    # Add migration logic here if needed in the future

def main():
    """Main function to run the migration"""
    print("🚀 Starting category migration...")
    
    # Check if categories exist
    if not frappe.db.exists("DocType", "Bloomers Category"):
        print("❌ Bloomers Category doctype does not exist. Please create it first.")
        return
    
    # Check if sample categories exist
    category_count = frappe.db.count("Bloomers Category")
    if category_count == 0:
        print("❌ No categories found. Please run create_sample_categories.py first.")
        return
    
    print(f"✅ Found {category_count} categories")
    
    # Migrate videos
    migrate_video_categories()
    
    # Migrate photo gallery
    migrate_photo_gallery_categories()
    
    # Migrate events
    migrate_event_categories()
    
    print("\n🎉 Migration complete!")
    print("You can now:")
    print("1. Check that videos have the correct categories assigned")
    print("2. Create new videos and events using the category dropdowns")
    print("3. Manage categories from the Bloomers Category list")

if __name__ == "__main__":
    main()
