# Photo Gallery System - Event Images Integration

This document explains the new unified photo gallery system that handles both regular gallery images and event-specific images.

## Overview

The Photo Gallery system now serves as a centralized location for all images, with the ability to mark images as event-related and link them to specific events. This eliminates the need for separate child tables and provides better organization.

## System Architecture

### Photo Gallery DocType Fields

**Bloomers Photo Gallery** now includes:

- `title`: Image title/caption
- `image`: The actual image file
- `category`: Link to Bloomers Category (unified categories)
- `is_event_image`: Checkbox to mark if image is event-related
- `event`: Link to specific Bloomers Events (only shown when is_event_image is checked)
- `published`: Whether the image is visible on the website
- `description`: Optional description

### Event Integration

- **Event Detail Pages**: Automatically fetch and display images marked as event images
- **Photo Gallery**: Can filter to show only event images or regular gallery images
- **Unified Management**: All images managed in one place

## Benefits

1. **Centralized Management**: All images in one DocType
2. **Flexible Organization**: Images can be both gallery and event images
3. **Better Performance**: No complex child table queries
4. **Unified Categories**: Same category system for all content
5. **Easy Filtering**: Can filter images by type, event, category, etc.

## Usage Guide

### Creating Event Images

1. Go to **Bloomers Photo Gallery**
2. Click **New**
3. Fill in the details:
   - **Title**: Image caption/title
   - **Image**: Upload the image file
   - **Category**: Select appropriate category
   - **Is Event Image**: ✅ Check this box
   - **Event**: Select the specific event
   - **Published**: ✅ Check to make visible
   - **Description**: Optional description

### Creating Regular Gallery Images

1. Go to **Bloomers Photo Gallery**
2. Click **New**
3. Fill in the details:
   - **Title**: Image caption/title
   - **Image**: Upload the image file
   - **Category**: Select appropriate category
   - **Is Event Image**: ❌ Leave unchecked (default)
   - **Published**: ✅ Check to make visible
   - **Description**: Optional description

### Managing Images

- **Filter by Type**: Use the list view filters to show only event images or regular gallery images
- **Filter by Event**: For event images, you can filter by specific events
- **Filter by Category**: Filter by category across all image types
- **Bulk Operations**: Select multiple images for bulk updates

## Migration Process

### Step 1: Run Database Migration

```bash
cd /home/frappe/frappe-bench
bench --site bloomersland.com.ng migrate
```

### Step 2: Create Sample Categories (if not done already)

```bash
bench --site bloomersland.com.ng console
```

Then run:
```python
exec(open('create_sample_categories.py').read())
```

### Step 3: Migrate Existing Event Images

```python
exec(open('migrate_event_images.py').read())
```

### Step 4: Verify Migration

1. Check Photo Gallery for migrated images
2. Visit event detail pages to verify images display correctly
3. Test creating new event images

## Event Detail Page Integration

The event detail page (`www/event_detail.py`) now:

1. Fetches images from Photo Gallery where `is_event_image=1` and `event=current_event`
2. Displays them in the event gallery section
3. Uses the image title as caption
4. Orders by creation date (newest first)

## API Functions

### Get Event Images

```python
@frappe.whitelist()
def get_event_images(event_name):
    """Get all images for a specific event"""
    images = frappe.get_all(
        "Bloomers Photo Gallery",
        filters={
            "is_event_image": 1,
            "event": event_name,
            "published": 1
        },
        fields=["name", "image", "title", "description"],
        order_by="creation desc"
    )
    return images
```

### Get Gallery Images by Category

```python
@frappe.whitelist()
def get_gallery_images_by_category(category_name, event_images_only=False):
    """Get gallery images filtered by category and optionally event images only"""
    filters = {
        "category": category_name,
        "published": 1
    }
    
    if event_images_only:
        filters["is_event_image"] = 1
    
    images = frappe.get_all(
        "Bloomers Photo Gallery",
        filters=filters,
        fields=["name", "image", "title", "description", "event"],
        order_by="creation desc"
    )
    return images
```

## Troubleshooting

### Event Images Not Showing

1. **Check Image Settings**:
   - Is `is_event_image` checked?
   - Is the correct event selected?
   - Is `published` checked?

2. **Check Event Details**:
   - Is the event published?
   - Does the event name match exactly?

3. **Check Image File**:
   - Is the image file uploaded correctly?
   - Is the file path valid?

### Migration Issues

1. **Run Verification**:
   ```python
   exec(open('migrate_event_images.py').read())
   # This will show verification results
   ```

2. **Check Database**:
   - Verify Photo Gallery has new fields
   - Check that migrated images have correct settings

### Performance Issues

1. **Optimize Queries**: Use appropriate filters when fetching images
2. **Image Optimization**: Ensure images are properly sized
3. **Caching**: Consider implementing caching for frequently accessed images

## Future Enhancements

1. **Image Ordering**: Add sequence field for custom ordering
2. **Image Metadata**: Add EXIF data extraction
3. **Bulk Upload**: Interface for uploading multiple images at once
4. **Image Resizing**: Automatic thumbnail generation
5. **Search Functionality**: Full-text search across image titles and descriptions
6. **Image Analytics**: Track image views and popularity

## Rollback Plan

If you need to rollback to the old system:

1. **Restore Child Table**: Add back `events_images` field to Bloomers Events
2. **Restore Event Detail Code**: Revert `event_detail.py` to use child table
3. **Migrate Back**: Create script to move images back to child table
4. **Remove New Fields**: Remove `is_event_image` and `event` from Photo Gallery

## Support

For issues or questions:

1. Check the migration logs
2. Verify database structure
3. Test with sample data
4. Review error logs in Frappe

This system provides a robust, scalable solution for managing all images while maintaining the flexibility to organize them by events, categories, and other criteria.
