#!/usr/bin/env python3
"""
Script to create sample events and videos for testing
Run this in the Frappe bench console: bench --site [site-name] console
"""

import frappe

def create_sample_events():
    """Create sample events"""
    events_data = [
        {
            "title": "Cultural Day Celebration 2024",
            "description": "<p>Join us for our annual cultural day celebration featuring traditional dances, music, and food from around the world. This event showcases the diversity and richness of our school community.</p><p>Activities include:</p><ul><li>Traditional dance performances</li><li>International food fair</li><li>Cultural art exhibition</li><li>Student presentations</li></ul>",
            "published": 1
        },
        {
            "title": "Science Fair 2024",
            "description": "<p>Students showcase their innovative science projects and experiments in our annual science fair. This event demonstrates the creativity and scientific thinking of our students.</p><p>Categories include:</p><ul><li>Physics experiments</li><li>Chemistry demonstrations</li><li>Biology projects</li><li>Environmental studies</li></ul>",
            "published": 1
        },
        {
            "title": "Sports Day 2024",
            "description": "<p>Fun-filled sports activities and competitions for all students to promote physical fitness and teamwork. This event emphasizes the importance of sports in education.</p><p>Events include:</p><ul><li>Track and field competitions</li><li>Team sports tournaments</li><li>Fun races and games</li><li>Award ceremonies</li></ul>",
            "published": 1
        },
        {
            "title": "Art Exhibition 2024",
            "description": "<p>Display of amazing artwork created by our talented students in various mediums. This exhibition celebrates creativity and artistic expression.</p><p>Featured works include:</p><ul><li>Paintings and drawings</li><li>Sculptures and crafts</li><li>Digital art pieces</li><li>Photography projects</li></ul>",
            "published": 1
        }
    ]
    
    for event_data in events_data:
        # Check if event already exists
        if frappe.db.exists("Bloomers Events", {"title": event_data["title"]}):
            print(f"Event '{event_data['title']}' already exists, skipping...")
            continue
            
        try:
            event = frappe.new_doc("Bloomers Events")
            event.title = event_data["title"]
            event.description = event_data["description"]
            event.published = event_data["published"]
            event.insert()
            print(f"✅ Created event: {event.name} - {event.title}")
        except Exception as e:
            print(f"❌ Error creating event '{event_data['title']}': {str(e)}")

def create_sample_videos():
    """Create sample videos"""
    videos_data = [
        {
            "title": "School Tour 2024",
            "description": "<p>Take a virtual tour of our beautiful school facilities and see what makes Bloomers Land School special. This video showcases our modern classrooms, library, playground, and other facilities.</p>",
            "youtube_url": "https://www.youtube.com/watch?v=dQw4w9WgXcQ",
            "category": "School Tours",
            "duration": "5:30",
            "featured": 1,
            "published": 1
        },
        {
            "title": "Cultural Day Highlights 2024",
            "description": "<p>Watch highlights from our amazing cultural day celebration featuring performances from students. See the beautiful diversity of our school community.</p>",
            "youtube_url": "https://www.youtube.com/watch?v=dQw4w9WgXcQ",
            "category": "Cultural Events",
            "duration": "8:15",
            "featured": 0,
            "published": 1
        },
        {
            "title": "Science Fair Projects 2024",
            "description": "<p>Students showcase their innovative science projects and explain their experiments. Discover the creativity and scientific thinking of our young scientists.</p>",
            "youtube_url": "https://www.youtube.com/watch?v=dQw4w9WgXcQ",
            "category": "Educational",
            "duration": "12:45",
            "featured": 0,
            "published": 1
        },
        {
            "title": "Sports Day Highlights 2024",
            "description": "<p>Highlights from our exciting sports day with competitions and team activities. Watch our students excel in various sports and games.</p>",
            "youtube_url": "https://www.youtube.com/watch?v=dQw4w9WgXcQ",
            "category": "Sports",
            "duration": "6:20",
            "featured": 1,
            "published": 1
        }
    ]
    
    for video_data in videos_data:
        # Check if video already exists
        if frappe.db.exists("Bloomers Videos", {"title": video_data["title"]}):
            print(f"Video '{video_data['title']}' already exists, skipping...")
            continue
            
        try:
            video = frappe.new_doc("Bloomers Videos")
            video.title = video_data["title"]
            video.description = video_data["description"]
            video.youtube_url = video_data["youtube_url"]
            video.category = video_data["category"]
            video.duration = video_data["duration"]
            video.featured = video_data["featured"]
            video.published = video_data["published"]
            video.insert()
            print(f"✅ Created video: {video.name} - {video.title}")
        except Exception as e:
            print(f"❌ Error creating video '{video_data['title']}': {str(e)}")

def main():
    """Main function to create sample data"""
    print("🚀 Creating sample events and videos...")
    
    # Check if doctypes exist
    if not frappe.db.exists("DocType", "Bloomers Events"):
        print("❌ Bloomers Events doctype does not exist!")
        return
        
    if not frappe.db.exists("DocType", "Bloomers Videos"):
        print("❌ Bloomers Videos doctype does not exist!")
        return
    
    print("\n📅 Creating sample events...")
    create_sample_events()
    
    print("\n🎥 Creating sample videos...")
    create_sample_videos()
    
    print("\n🎉 Sample data creation complete!")
    print("You can now:")
    print("1. Refresh your homepage")
    print("2. Click the Events button to see real events")
    print("3. Click the Videos button to see real videos")

if __name__ == "__main__":
    main()
