from dataclasses import dataclass
@dataclass
class Invoice:
    invoice_number: str
    customer_name: str
    amount: float
    due_date: str

class Validate:
    def validate(self,invoice):
        if invoice.amount < 0:
            return "Invalid amount"
        if not invoice.customer_name:
            return "Customer name is required"
        if not invoice.invoice_number:
            return "Invoice number is required"
        if not invoice.due_date:
            return "Due date is required"
        return "All Correct!"
i=Invoice("INV001", "Nav", 150.0, "16-12-2026")
v=Validate()
print(v.validate(i))