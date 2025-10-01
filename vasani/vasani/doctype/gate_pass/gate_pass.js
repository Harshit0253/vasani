// // Copyright (c) 2025, abhishekbhavsar2692@gmail.com and contributors
// // For license information, please see license.txt

// // frappe.ui.form.on("Gate Pass", {
// // 	refresh(frm) {

// // 	},
// // });
// frappe.ui.form.on('Delivery Note', {
//     refresh: function(frm) {
//         if(frm.doc.docstatus == 1){ // Submit pachi
//             // Add Create button menu
//             frm.add_custom_button(__('Gate Pass'), function() {
//                 // Prompt dialog to select existing Gate Pass
//                 let d = new frappe.ui.Dialog({
//                     title: 'Gate Pass',
//                     fields: [
//                         {
//                             label: 'Gate Pass',
//                             fieldname: 'Gate_Pass',
//                             fieldtype: 'Link',
//                             options: 'Gate Pass', // Already existing doctype
//                             reqd: 1
//                         }
//                     ],
//                     primary_action_label: 'Open',
//                     primary_action: function(values) {
//                         // Open selected Gate Pass
//                         frappe.set_route('Form', 'Gate Pass', values.gate_pass);
//                         d.hide();
//                     }
//                 });
//                 d.show();
//             }, 'Create');
//         }
//     }
// });
