#!/usr/bin/env python3
"""
Migration script to move event images from Bloomers Events child table to Bloomers Photo Gallery
Run this in the Frappe bench console after updating the Photo Gallery DocType
"""

import frappe

def migrate_event_images_to_gallery():
    """Migrate event images from child table to photo gallery"""
    
    print("🔄 Migrating event images to photo gallery...")
    
    # Get all events that have images in the child table
    events = frappe.get_all("Bloomers Events", 
                           fields=["name", "title"], 
                           filters={"published": 1})
    
    migrated_count = 0
    error_count = 0
    total_images = 0
    
    for event in events:
        try:
            # Get the event document to access child table
            event_doc = frappe.get_doc("Bloomers Events", event.name)
            
            # Check if event has images in child table
            if hasattr(event_doc, 'events_images') and event_doc.events_images:
                print(f"📸 Processing event: {event.title} ({event.name})")
                
                for img_row in event_doc.events_images:
                    try:
                        # Create new photo gallery entry
                        gallery_doc = frappe.new_doc("Bloomers Photo Gallery")
                        
                        # Set basic information
                        gallery_doc.title = img_row.caption or f"Image from {event.title}"
                        gallery_doc.image = img_row.image
                        gallery_doc.description = img_row.caption or f"Image from event: {event.title}"
                        
                        # Set as event image
                        gallery_doc.is_event_image = 1
                        gallery_doc.event = event.name
                        
                        # Validate the document before saving
                        gallery_doc.validate()
                        
                        # Set category - try to get from event or use default
                        if hasattr(event_doc, 'category') and event_doc.category:
                            gallery_doc.category = event_doc.category
                        else:
                            # Set default category
                            general_category = frappe.get_doc("Bloomers Category", {"category_name": "General"})
                            gallery_doc.category = general_category.name
                        
                        # Set as published
                        gallery_doc.published = 1
                        
                        # Save the document
                        gallery_doc.insert()
                        
                        print(f"  ✅ Migrated image: {gallery_doc.title}")
                        migrated_count += 1
                        total_images += 1
                        
                    except Exception as e:
                        print(f"  ❌ Error migrating image for event {event.name}: {str(e)}")
                        error_count += 1
                        total_images += 1
                        
        except Exception as e:
            print(f"❌ Error processing event {event.name}: {str(e)}")
            error_count += 1
    
    print(f"\n📊 Migration complete!")
    print(f"✅ Successfully migrated: {migrated_count} images")
    print(f"❌ Errors: {error_count} images")
    print(f"📸 Total images processed: {total_images}")
    print(f"🎉 Events processed: {len(events)}")
    
    if migrated_count > 0:
        print(f"\n🎯 Next steps:")
        print(f"1. Verify images appear in Photo Gallery with 'Is Event Image' checked")
        print(f"2. Check that event detail pages show the migrated images")
        print(f"3. Once verified, you can remove the events_images child table from Bloomers Events")

def verify_migration():
    """Verify that the migration worked correctly"""
    
    print("\n🔍 Verifying migration...")
    
    # Count event images in photo gallery
    event_images_count = frappe.db.count("Bloomers Photo Gallery", {
        "is_event_image": 1,
        "published": 1
    })
    
    print(f"📸 Event images in Photo Gallery: {event_images_count}")
    
    # Count events with images
    events_with_images = frappe.db.sql("""
        SELECT DISTINCT event, COUNT(*) as image_count
        FROM `tabBloomers Photo Gallery`
        WHERE is_event_image = 1 AND published = 1
        GROUP BY event
        ORDER BY image_count DESC
    """, as_dict=True)
    
    print(f"🎉 Events with images: {len(events_with_images)}")
    
    for event_data in events_with_images[:5]:  # Show top 5
        event_name = frappe.db.get_value("Bloomers Events", event_data.event, "title")
        print(f"  - {event_name}: {event_data.image_count} images")
    
    if len(events_with_images) > 5:
        print(f"  ... and {len(events_with_images) - 5} more events")

def main():
    """Main function to run the migration"""
    print("🚀 Starting event images migration to photo gallery...")
    
    # Check if Photo Gallery has the new fields
    try:
        frappe.get_meta("Bloomers Photo Gallery").get_field("is_event_image")
        frappe.get_meta("Bloomers Photo Gallery").get_field("event")
        print("✅ Photo Gallery DocType has required fields")
    except Exception as e:
        print(f"❌ Photo Gallery DocType missing required fields: {str(e)}")
        print("Please run migration first: bench --site your-site-name migrate")
        return
    
    # Run migration
    migrate_event_images_to_gallery()
    
    # Verify migration
    verify_migration()
    
    print("\n🎉 Migration complete!")
    print("You can now:")
    print("1. Check the Photo Gallery to see migrated images")
    print("2. Visit event detail pages to see images displayed")
    print("3. Create new event images directly in Photo Gallery")

if __name__ == "__main__":
    main()
