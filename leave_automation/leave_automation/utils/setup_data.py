import frappe

def setup_organisation_structure():
    """
    Creates initial Departments and Designations.
    Can be run via bench execute:
    bench execute leave_automation.leave_automation.utils.setup_data.setup_organisation_structure
    """
    create_departments()
    create_designations()
    frappe.db.commit()

def create_departments():
    departments = ["Engineering", "HR"]
    for dept_name in departments:
        if not frappe.db.exists("Department", dept_name):
            doc = frappe.new_doc("Department")
            doc.department_name = dept_name
            doc.company = frappe.defaults.get_user_default("Company") or frappe.get_all("Company")[0].name
            doc.insert(ignore_permissions=True)
            frappe.msgprint(f"Department created: {dept_name}")
        else:
            frappe.msgprint(f"Department already exists: {dept_name}")

def create_designations():
    designations = ["Developer", "Manager"]
    for designation_name in designations:
        if not frappe.db.exists("Designation", designation_name):
            doc = frappe.new_doc("Designation")
            doc.designation_name = designation_name
            doc.insert(ignore_permissions=True)
            frappe.msgprint(f"Designation created: {designation_name}")
        else:
            frappe.msgprint(f"Designation already exists: {designation_name}")
