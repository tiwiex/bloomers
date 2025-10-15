// Add image preview for event images
frappe.ui.form.on('Bloomers Event Images', {
    refresh: function(frm) {
        // This will run when the child table is loaded
    },
    image: function(frm, cdt, cdn) {
        // This will run when the image field changes
        var row = locals[cdt][cdn];
        if (row.image) {
            // Set the image preview
            var $img_wrapper = $(`[data-fieldname="${row.name}"] [data-fieldname="image"]`).closest('.form-group').find('.missing-image');
            if ($img_wrapper.length) {
                $img_wrapper.html(`
                    <div class="image-preview">
                        <img src="${row.image}" class="img-responsive" style="max-height: 100px; max-width: 100%;">
                    </div>
                `);
            }
        }
    }
});

// Add CSS for image preview
frappe.ready(function() {
    $("<style>").text(`
        .image-preview {
            margin-top: 10px;
            padding: 5px;
            border: 1px solid #d1d8dd;
            border-radius: 3px;
            background: #fff;
            text-align: center;
            max-width: 200px;
        }
        .image-preview img {
            max-height: 100px;
            max-width: 100%;
        }
    `).appendTo("head");
});
