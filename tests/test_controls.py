from odoo_finance_data_auditor.rules import duplicate_vendor_bill_references


def test_missing_is_distinct(sample_data):
    bills = sample_data["vendor_bills"].iloc[:2].copy()
    bills["reference"] = ["  ", None]
    issues = duplicate_vendor_bill_references({"vendor_bills": bills}, None)
    assert [r.issue_type for r in issues] == ["Missing vendor bill reference"] * 2
    bills["reference"] = [" ref ", "REF"]
    issues = duplicate_vendor_bill_references({"vendor_bills": bills}, None)
    assert [r.issue_type for r in issues] == ["Duplicate vendor bill reference"] * 2
