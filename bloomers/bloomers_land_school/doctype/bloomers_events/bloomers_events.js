// Main form handling for Bloomers Events - based on working example
frappe.ui.form.on('Bloomers Events', {
    refresh: function(frm) {
        console.log("Bloomers Events form refreshed");
        
        // Add custom CSS for grid rows
        if (!document.getElementById('event-grid-style')) {
            const style = document.createElement('style');
            style.id = 'event-grid-style';
            style.textContent = `
                .grid-row {
                    min-height: 100px !important;
                }
                .grid-row .grid-static-col {
                    height: 100px !important;
                    padding: 5px !important;
                }
                .event-image-preview {
                    height: 90px;
                    width: 90px;
                    display: flex;
                    align-items: center;
                    justify-content: center;
                    overflow: hidden;
                    border: 2px solid #ddd;
                    border-radius: 8px;
                    background: #f8f9fa;
                }
                .event-image-preview img {
                    max-width: 100%;
                    max-height: 100%;
                    object-fit: contain;
                }
            `;
            document.head.appendChild(style);
        }

        // Apply to existing rows
        if (frm.fields_dict.events_images && frm.fields_dict.events_images.grid) {
            frm.fields_dict.events_images.grid.grid_rows.forEach(row => {
                console.log("Processing row:", row);
                if (row.doc.image) {
                    console.log("Found image:", row.doc.image);
                    $(row.columns.image).html(`
                        <div class="event-image-preview">
                            <img src="${row.doc.image}">
                        </div>
                    `);
                }
            });
        }
    },
    
    events_images_add: function(frm, cdt, cdn) {
        console.log("New row added to events_images");
        
        // Set default sequence number if not set
        let row = locals[cdt][cdn];
        if (!row.sequence_no) {
            row.sequence_no = frm.fields_dict.events_images.get_value().length;
        }
    },
    
    events_images_remove: function(frm, cdt, cdn) {
        console.log("Row removed from events_images");
    }
});

// Handle child table image changes
frappe.ui.form.on('Bloomers Event Images', {
    image: function(frm, cdt, cdn) {
        console.log("Image changed in Bloomers Event Images");
        let row = locals[cdt][cdn];
        if (row.image) {
            console.log("New image value:", row.image);
            // Try multiple selectors to find the right element
            let $wrapper = $(`div[data-fieldname="image"][data-idx="${row.idx}"]`);
            if ($wrapper.length === 0) {
                $wrapper = $(`[data-doctype="${cdt}"][data-name="${cdn}"] [data-fieldname="image"]`);
            }
            if ($wrapper.length === 0) {
                $wrapper = $(`div[data-fieldname="image"]:has([data-idx="${row.idx}"])`);
            }
            
            console.log("Found wrapper:", $wrapper.length);
            if ($wrapper.length > 0) {
                $wrapper.html(`
                    <div class="event-image-preview">
                        <img src="${row.image}">
                    </div>
                `);
            }
        }
    }
});