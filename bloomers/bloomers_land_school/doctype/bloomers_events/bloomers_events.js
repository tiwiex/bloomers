console.log("Bloomers Events form script loaded");

frappe.ui.form.on('Bloomers Events', {
    refresh: function(frm) {
        console.log("=== BLOOMERS EVENTS FORM REFRESH ===");
        console.log("Form fields:", Object.keys(frm.fields_dict));
        
        // Check if published field exists and set default
        if (frm.get_field('published') && !frm.doc.published) {
            frm.set_value('published', 1);
        }
        
        // Check if events_images field exists
        const eventsImagesField = frm.get_field('events_images');
        if (eventsImagesField) {
            console.log("✅ events_images field found:", eventsImagesField);
            console.log("Field type:", eventsImagesField.fieldtype);
            console.log("Field options:", eventsImagesField.options);
            
            // Check if grid exists
            if (eventsImagesField.grid) {
                console.log("✅ Grid found:", eventsImagesField.grid);
                console.log("Grid rows:", eventsImagesField.grid.grid_rows);
                
                // Process existing rows
                if (eventsImagesField.grid.grid_rows && eventsImagesField.grid.grid_rows.length > 0) {
                    console.log(`Processing ${eventsImagesField.grid.grid_rows.length} existing rows`);
                    eventsImagesField.grid.grid_rows.forEach((row, index) => {
                        console.log(`Row ${index}:`, row);
                        if (row.columns && row.columns.image) {
                            console.log(`Row ${index} image column:`, row.columns.image);
                            if (row.doc && row.doc.image) {
                                $(row.columns.image).html(`
                                    <div style="height: 90px; width: 90px; border: 1px solid #ddd; display: flex; align-items: center; justify-content: center;">
                                        <img src="${row.doc.image}" style="max-width: 100%; max-height: 100%; object-fit: contain;">
                                    </div>
                                `);
                            } else {
                                $(row.columns.image).html(`
                                    <div style="height: 90px; width: 90px; border: 1px solid #ddd; display: flex; align-items: center; justify-content: center; color: #999;">
                                        No Image
                                    </div>
                                `);
                            }
                        }
                    });
                } else {
                    console.log("No existing rows found");
                }
            } else {
                console.log("❌ Grid not found in events_images field");
            }
        } else {
            console.log("❌ events_images field not found");
            console.log("Available fields:", Object.keys(frm.fields_dict));
        }
    }
});

// Handle child table events - try multiple approaches
frappe.ui.form.on('Bloomers Event Images', {
    refresh: function(frm, cdt, cdn) {
        console.log("=== CHILD TABLE REFRESH ===");
        console.log("cdt:", cdt, "cdn:", cdn);
        
        // Let's see what fields are available in the child table
        if (cdt && cdn) {
            let row = locals[cdt][cdn];
            console.log("Child table row data:", row);
            console.log("Child table row keys:", Object.keys(row));
        }
    },
    
    image: function(frm, cdt, cdn) {
        console.log("=== IMAGE CHANGED (Bloomers Event Images) ===");
        console.log("cdt:", cdt, "cdn:", cdn);
        
        let row = locals[cdt][cdn];
        console.log("Row data:", row);
        console.log("Row keys:", Object.keys(row));
        
        if (row.image) {
            console.log("New image value:", row.image);
            
            // Try multiple selectors to find the image field
            let selectors = [
                `div[data-fieldname="image"][data-idx="${row.idx}"]`,
                `[data-fieldname="image"][data-idx="${row.idx}"]`,
                `div[data-idx="${row.idx}"] .grid-static-col[data-fieldname="image"]`,
                `div[data-idx="${row.idx}"] [data-fieldname="image"]`
            ];
            
            let $wrapper = null;
            for (let selector of selectors) {
                $wrapper = $(selector);
                if ($wrapper.length > 0) {
                    console.log(`Found wrapper with selector: ${selector}`);
                    break;
                }
            }
            
            if ($wrapper && $wrapper.length > 0) {
                $wrapper.html(`
                    <div style="height: 90px; width: 90px; border: 1px solid #ddd; display: flex; align-items: center; justify-content: center;">
                        <img src="${row.image}" style="max-width: 100%; max-height: 100%; object-fit: contain;">
                    </div>
                `);
                console.log("Image updated successfully");
            } else {
                console.log("❌ Could not find image wrapper with any selector");
                console.log("Available elements with data-idx:", $(`[data-idx="${row.idx}"]`));
                console.log("Available elements with data-fieldname=image:", $(`[data-fieldname="image"]`));
            }
        }
    },
    
    events_images_add: function(frm, cdt, cdn) {
        console.log("=== NEW ROW ADDED (events_images_add) ===");
        console.log("cdt:", cdt, "cdn:", cdn);
        
        let row = locals[cdt][cdn];
        console.log("New row data:", row);
        console.log("New row keys:", Object.keys(row));
        
        // Wait a bit for the DOM to be ready
        setTimeout(() => {
            let selectors = [
                `div[data-fieldname="image"][data-idx="${row.idx}"]`,
                `[data-fieldname="image"][data-idx="${row.idx}"]`,
                `div[data-idx="${row.idx}"] .grid-static-col[data-fieldname="image"]`,
                `div[data-idx="${row.idx}"] [data-fieldname="image"]`
            ];
            
            let $wrapper = null;
            for (let selector of selectors) {
                $wrapper = $(selector);
                if ($wrapper.length > 0) {
                    console.log(`Found wrapper with selector: ${selector}`);
                    break;
                }
            }
            
            if ($wrapper && $wrapper.length > 0) {
                $wrapper.html(`
                    <div style="height: 90px; width: 90px; border: 1px solid #ddd; display: flex; align-items: center; justify-content: center; color: #999;">
                        No Image
                    </div>
                `);
                console.log("Placeholder added successfully");
            } else {
                console.log("❌ Could not find image wrapper for new row");
                console.log("Available elements with data-idx:", $(`[data-idx="${row.idx}"]`));
            }
        }, 300);
    }
});

// Try alternative event names
frappe.ui.form.on('event_images_add', function(frm, cdt, cdn) {
    console.log("=== NEW ROW ADDED (event_images_add) ===");
    console.log("cdt:", cdt, "cdn:", cdn);
    
    let row = locals[cdt][cdn];
    console.log("New row data:", row);
    
    setTimeout(() => {
        let selectors = [
            `div[data-fieldname="image"][data-idx="${row.idx}"]`,
            `[data-fieldname="image"][data-idx="${row.idx}"]`,
            `div[data-idx="${row.idx}"] .grid-static-col[data-fieldname="image"]`,
            `div[data-idx="${row.idx}"] [data-fieldname="image"]`
        ];
        
        let $wrapper = null;
        for (let selector of selectors) {
            $wrapper = $(selector);
            if ($wrapper.length > 0) {
                console.log(`Found wrapper with selector: ${selector}`);
                break;
            }
        }
        
        if ($wrapper && $wrapper.length > 0) {
            $wrapper.html(`
                <div style="height: 90px; width: 90px; border: 1px solid #ddd; display: flex; align-items: center; justify-content: center; color: #999;">
                    No Image
                </div>
            `);
            console.log("Placeholder added successfully");
        } else {
            console.log("❌ Could not find image wrapper for new row");
        }
    }, 300);
});

console.log("Bloomers Events script setup complete");
