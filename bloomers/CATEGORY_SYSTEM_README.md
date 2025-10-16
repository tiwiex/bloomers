# Bloomers Category System

This document explains the new flexible category system implemented for Bloomers Land School.

## Overview

The category system allows you to manage categories centrally and use them across different content types (videos, events, etc.) for better organization and filtering.

## Components

### 1. Bloomers Category DocType

**Location**: `bloomers_land_school/doctype/bloomers_category/`

**Fields**:
- `category_name`: The display name of the category (required, unique)
- `description`: Optional description of the category
- `color`: Color code for the category (used in UI)
- `is_active`: Whether the category is active/available
- `sort_order`: Order for displaying categories
- `usage_info`: Information about how categories are used

### 2. Updated DocTypes

**Bloomers Videos**: Now uses a Link field to Bloomers Category instead of a Select field
**Bloomers Events**: Now includes a Category Link field
**Bloomers Photo Gallery**: Now uses a Link field to Bloomers Category instead of a Select field

## Setup Instructions

### 1. Install the New DocType

```bash
cd /home/frappe/frappe-bench
bench --site your-site-name migrate
```

### 2. Create Sample Categories

```bash
cd /home/frappe/frappe-bench
bench --site your-site-name console
```

Then run:
```python
exec(open('create_sample_categories.py').read())
```

### 3. Migrate Existing Data (if needed)

If you have existing videos with categories, run:
```python
exec(open('migrate_categories.py').read())
```

## Benefits

1. **Centralized Management**: All categories are managed in one place
2. **Flexible**: Easy to add, edit, or remove categories
3. **Consistent**: Same categories can be used across videos and events
4. **Color Coding**: Each category can have its own color for better visual organization
5. **Sorting**: Categories can be ordered as needed
6. **Active/Inactive**: Categories can be temporarily disabled without deletion

## Usage

### Creating Categories

1. Go to **Bloomers Category** in the sidebar
2. Click **New**
3. Fill in the category details:
   - **Category Name**: Display name (e.g., "Sports", "Cultural Events")
   - **Description**: Optional description
   - **Color**: Choose a color for the category
   - **Is Active**: Check to make it available
   - **Sort Order**: Number for ordering (lower numbers appear first)

### Using Categories

1. **In Videos**: When creating/editing a video, select a category from the dropdown
2. **In Events**: When creating/editing an event, select a category from the dropdown
3. **In Photo Gallery**: When creating/editing a photo, select a category from the dropdown
4. **Filtering**: Categories can be used to filter content on the website

### Managing Categories

- **Edit**: Change name, description, color, or sort order
- **Deactivate**: Uncheck "Is Active" to hide from dropdowns
- **Delete**: Only possible if not used by any videos, events, or photos
- **Reorder**: Change sort order to change display order

## API Functions

The system includes helper functions:

- `get_active_categories()`: Get all active categories
- `get_category_options()`: Get category options for form dropdowns

## Sample Categories

The system comes with these default categories:

1. **General** - General content and activities
2. **School Activities** - Regular school activities and programs  
3. **Educational** - Educational content and learning activities
4. **Cultural Events** - Cultural celebrations and events
5. **Sports** - Sports activities and competitions
6. **Arts & Crafts** - Creative arts and craft activities
7. **Music & Dance** - Musical and dance performances
8. **Parent Testimonials** - Testimonials and feedback from parents
9. **School Tours** - Virtual and physical school tours

## Migration Notes

- Existing videos with old Select field categories will need to be migrated
- The migration script maps old category names to new category records
- Events will get the new category field but existing events won't have categories assigned

## Troubleshooting

### Category Not Showing in Dropdown
- Check if the category is marked as "Is Active"
- Verify the category exists in the Bloomers Category list

### Cannot Delete Category
- Categories cannot be deleted if they are used by videos or events
- First, change the category of all videos/events using that category
- Then delete the category

### Migration Issues
- Run the migration script after creating sample categories
- Check the console output for any errors
- Verify that all videos have been migrated correctly

## Future Enhancements

- Category-based filtering on the website
- Category-specific styling
- Category analytics and reporting
- Bulk category operations
