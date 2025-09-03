#!/usr/bin/env python3
"""
Script to create a test event for the Bloomers Events system
Run this in the Frappe bench console
"""

import frappe

def create_test_event():
    """Create a test event to verify the system works"""
    
    # Check if the doctype exists
    if not frappe.db.exists("DocType", "Bloomers Events"):
        print("❌ Bloomers Events doctype does not exist. Please install the app first.")
        return
    
    # Check if test event already exists
    if frappe.db.exists("Bloomers Events", "test-event-2024"):
        print("✅ Test event already exists.")
        return
    
    try:
        # Create the event
        event = frappe.new_doc("Bloomers Events")
        event.title = "Test School Event 2024"
        event.description = """
        <p>This is a test event to verify that the Bloomers Events system is working correctly.</p>
        <p>Join us for an exciting day of learning and fun at Bloomers Land School!</p>
        <p>Activities will include:</p>
        <ul>
            <li>Interactive learning sessions</li>
            <li>Creative workshops</li>
            <li>Team building activities</li>
            <li>Educational games</li>
        </ul>
        <p>This event demonstrates the full functionality of our events system.</p>
        """
        event.published = 1
        
        # Save the event
        event.insert()
        print(f"✅ Test event created successfully: {event.name}")
        
        # Add some test images (without actual image files for now)
        add_test_images(event.name)
        
        print("🎉 Test event setup complete! You can now:")
        print("1. Visit /events to see the event listed")
        print("2. Click on the event to view details")
        print("3. Test the image functionality in the admin panel")
        
    except Exception as e:
        print(f"❌ Error creating test event: {str(e)}")

def add_test_images(event_name):
    """Add test image entries to the event"""
    
    # Check if the child table doctype exists
    if not frappe.db.exists("DocType", "Bloomers Event Images"):
        print("❌ Bloomers Event Images doctype does not exist.")
        return
    
    try:
        # Create test image entries
        test_images = [
            {
                "caption": "Students in Classroom",
                "sequence_no": 1
            },
            {
                "caption": "Art Workshop",
                "sequence_no": 2
            },
            {
                "caption": "Science Lab",
                "sequence_no": 3
            }
        ]
        
        for img_data in test_images:
            img_doc = frappe.new_doc("Bloomers Event Images")
            img_doc.parent = event_name
            img_doc.parenttype = "Bloomers Events"
            img_doc.parentfield = "events_images"
            img_doc.caption = img_data["caption"]
            img_doc.sequence_no = img_data["sequence_no"]
            img_doc.insert()
        
        print(f"✅ Added {len(test_images)} test image entries")
        
    except Exception as e:
        print(f"❌ Error adding test images: {str(e)}")

if __name__ == "__main__":
    create_test_event()
