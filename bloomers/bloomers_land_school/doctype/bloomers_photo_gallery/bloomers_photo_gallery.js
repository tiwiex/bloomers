// Custom JavaScript for Bloomers Photo Gallery

frappe.ui.form.on('Bloomers Photo Gallery', {
    refresh: function(frm) {
        // Add custom buttons
        add_custom_buttons(frm);
    },
    
    is_event_image: function(frm) {
        // Show/hide event field based on checkbox
        if (frm.doc.is_event_image) {
            frm.set_df_property('event', 'reqd', 1);
        } else {
            frm.set_df_property('event', 'reqd', 0);
            frm.set_value('event', '');
        }
    }
});

function add_custom_buttons(frm) {
    // Add a button to view the selected event
    if (!frm.is_new() && frm.doc.event) {
        frm.add_custom_button(__('View Event'), function() {
            frappe.set_route('Form', 'Bloomers Events', frm.doc.event);
        }, __('Actions'));
    }
    
    // Add a button to view in gallery
    if (!frm.is_new()) {
        frm.add_custom_button(__('View in Gallery'), function() {
            window.open(`/photo-gallery`, '_blank');
        }, __('Actions'));
    }
}
