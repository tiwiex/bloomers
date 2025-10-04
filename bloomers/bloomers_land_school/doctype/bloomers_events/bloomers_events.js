// Update the image field handling to use the correct event names
frappe.ui.form.on('Bloomers Event Images', {
    refresh: function(frm, cdt, cdn) {
        console.log("Refreshing Bloomers Event Images row");
        let row = locals[cdt][cdn];
        if (row.image) {
            // Update the image display
            let $wrapper = $(`[data-doctype="${cdt}"][data-name="${cdn}"] [data-fieldname="image"]`);
            if ($wrapper.length) {
                $wrapper.html(`
                    <div style="height: 90px; width: 90px; border: 1px solid #ddd; display: flex; 
                              align-items: center; justify-content: center; overflow: hidden;">
                        <img src="${row.image}" 
                             style="max-width: 100%; max-height: 100%; object-fit: contain;">
                    </div>
                `);
            }
        }
    },
    
    // This will trigger when the image field changes
    image: function(frm, cdt, cdn) {
        console.log("Image field changed");
        let row = locals[cdt][cdn];
        if (row.image) {
            // Force a refresh of the row
            frm.refresh_field('events_images');
        }
    }
});

// Handle new row addition
frappe.ui.form.on('Bloomers Events', {
    events_images_add: function(frm, cdt, cdn) {
        console.log("New row added to events_images");
        // Refresh the field to ensure proper rendering
        setTimeout(() => {
            frm.refresh_field('events_images');
        }, 100);
    }
});