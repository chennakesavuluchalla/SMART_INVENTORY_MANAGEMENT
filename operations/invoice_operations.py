from services.invoice_service import InvoiceService
from utils.pdf_generator import PDFGenerator


class InvoiceOperations:

    def __init__(self):
        self.invoice_service = InvoiceService()
        self.pdf_generator = PDFGenerator()

    def generate_invoice(self, user, generate_pdf=True):

        if generate_pdf:
            print("\n========== GENERATE PDF INVOICE ==========")
        else:
            print("\n========== VIEW SALES INVOICE ==========")

        try:
            sale_id = int(input("Enter Sale ID: "))

            invoice_data = self.invoice_service.get_invoice(
                sale_id,
                user
            )

            sale = invoice_data["sale"]
            items = invoice_data["items"]

            print("\n==============================================")
            print("                 SALES INVOICE")
            print("==============================================")

            print(f"Invoice Number : INV-{sale['sale_id']:05d}")
            print(f"Invoice Date   : {sale['sale_date']}")
            print(f"Employee       : {sale['employee_name']}")

            print("----------------------------------------------")

            if sale["customer_id"] is None:
                print("Customer       : Guest")
            else:
                print(f"Customer       : {sale['customer_name']}")
                print(f"Phone          : {sale['customer_phone']}")
                print(f"Email          : {sale['customer_email']}")
                print(f"Address        : {sale['customer_address']}")

            print("----------------------------------------------")

            print(
                f"{'Product':20}"
                f"{'Qty':>6}"
                f"{'Unit Price':>14}"
                f"{'Subtotal':>14}"
            )

            print("-" * 54)

            for item in items:
                print(
                    f"{item['product_name'][:20]:20}"
                    f"{item['quantity']:>6}"
                    f"{item['unit_price']:>14.2f}"
                    f"{item['subtotal']:>14.2f}"
                )

            print("-" * 54)

            print(f"Grand Total    : Rs. {sale['total_amount']:.2f}")
            print(f"Payment Method : {sale['payment_method']}")
            print(f"Status         : {sale['status']}")

            if sale["notes"]:
                print(f"Notes          : {sale['notes']}")

            print("==============================================")
            print("          THANK YOU FOR YOUR PURCHASE")
            print("==============================================")

            if generate_pdf:

                pdf_path = self.pdf_generator.generate_invoice_pdf(
                    invoice_data
                )

                print("\nPDF invoice generated successfully!")
                print("Saved at:", pdf_path)

        except PermissionError as error:
            print(f"Access denied: {error}")

        except ValueError as error:
            print(f"Error: {error}")

        except Exception as error:
            print(f"Unexpected error: {error}")