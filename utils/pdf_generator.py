import os
from xml.sax.saxutils import escape

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import mm
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle
)


class PDFGenerator:

    def __init__(self):
        self.output_folder = "invoices"
        os.makedirs(self.output_folder, exist_ok=True)

    def generate_invoice_pdf(self, invoice_data):

        sale = invoice_data["sale"]
        items = invoice_data["items"]

        invoice_number = f"INV-{sale['sale_id']:05d}"
        file_name = f"{invoice_number}.pdf"

        file_path = os.path.join(
            self.output_folder,
            file_name
        )

        document = SimpleDocTemplate(
            file_path,
            pagesize=A4,
            rightMargin=20 * mm,
            leftMargin=20 * mm,
            topMargin=20 * mm,
            bottomMargin=20 * mm
        )

        styles = getSampleStyleSheet()

        title_style = ParagraphStyle(
            "InvoiceTitle",
            parent=styles["Title"],
            fontSize=22,
            alignment=TA_CENTER,
            textColor=colors.HexColor("#17365D"),
            spaceAfter=10
        )

        heading_style = ParagraphStyle(
            "SectionHeading",
            parent=styles["Heading2"],
            fontSize=12,
            textColor=colors.HexColor("#17365D"),
            spaceAfter=6
        )

        cell_style = ParagraphStyle(
            "InvoiceCell",
            parent=styles["Normal"],
            fontSize=8,
            leading=11
        )

        story = []

        # Invoice heading
        story.append(
            Paragraph("SALES INVOICE", title_style)
        )

        story.append(Spacer(1, 8 * mm))

        # Invoice information
        invoice_details = [
            ["Invoice Number:", invoice_number],
            ["Invoice Date:", str(sale["sale_date"])],
            ["Employee:", escape(str(sale["employee_name"] or "N/A"))],
            ["Payment Method:", escape(str(sale["payment_method"] or "N/A"))],
            ["Status:", escape(str(sale["status"] or "N/A"))]
        ]

        details_table = Table(
            invoice_details,
            colWidths=[45 * mm, 110 * mm]
        )

        details_table.setStyle(
            TableStyle([
                ("FONTNAME", (0, 0), (0, -1), "Helvetica-Bold"),
                ("FONTSIZE", (0, 0), (-1, -1), 9),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 7),
                ("VALIGN", (0, 0), (-1, -1), "TOP")
            ])
        )

        story.append(details_table)
        story.append(Spacer(1, 8 * mm))

        # Customer information
        story.append(
            Paragraph("CUSTOMER DETAILS", heading_style)
        )

        if sale["customer_id"] is None:
            customer_name = "Guest"
        else:
            customer_name = sale["customer_name"] or "N/A"

        customer_details = [
            ["Customer:", Paragraph(escape(str(customer_name)), cell_style)],
            ["Phone:", Paragraph(escape(str(sale["customer_phone"] or "N/A")), cell_style)],
            ["Email:", Paragraph(escape(str(sale["customer_email"] or "N/A")), cell_style)],
            ["Address:", Paragraph(escape(str(sale["customer_address"] or "N/A")), cell_style)]
        ]

        customer_table = Table(
            customer_details,
            colWidths=[45 * mm, 110 * mm]
        )

        customer_table.setStyle(
            TableStyle([
                ("FONTNAME", (0, 0), (0, -1), "Helvetica-Bold"),
                ("FONTSIZE", (0, 0), (-1, -1), 9),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 6),
                ("VALIGN", (0, 0), (-1, -1), "TOP")
            ])
        )

        story.append(customer_table)
        story.append(Spacer(1, 10 * mm))

        # Product table
        story.append(
            Paragraph("PURCHASED ITEMS", heading_style)
        )

        table_data = [
            ["Product", "Quantity", "Unit Price (Rs.)", "Subtotal (Rs.)"]
        ]

        for item in items:
            table_data.append([
                Paragraph(
                    escape(str(item["product_name"])),
                    cell_style
                ),
                str(item["quantity"]),
                f"{item['unit_price']:.2f}",
                f"{item['subtotal']:.2f}"
            ])

        product_table = Table(
            table_data,
            colWidths=[65 * mm, 25 * mm, 35 * mm, 35 * mm],
            repeatRows=1
        )

        product_table.setStyle(
            TableStyle([
                ("BACKGROUND", (0, 0), (-1, 0),
                 colors.HexColor("#17365D")),
                ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
                ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
                ("FONTSIZE", (0, 0), (-1, -1), 8),
                ("ALIGN", (1, 1), (-1, -1), "RIGHT"),
                ("GRID", (0, 0), (-1, -1), 0.5, colors.grey),
                ("VALIGN", (0, 0), (-1, -1), "TOP"),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 8),
                ("TOPPADDING", (0, 0), (-1, -1), 8)
            ])
        )

        story.append(product_table)
        story.append(Spacer(1, 8 * mm))

        # Grand total
        total_table = Table(
            [
                ["GRAND TOTAL", f"Rs. {sale['total_amount']:.2f}"]
            ],
            colWidths=[120 * mm, 40 * mm]
        )

        total_table.setStyle(
            TableStyle([
                ("BACKGROUND", (0, 0), (-1, -1),
                 colors.HexColor("#D9EAF7")),
                ("FONTNAME", (0, 0), (-1, -1), "Helvetica-Bold"),
                ("FONTSIZE", (0, 0), (-1, -1), 12),
                ("ALIGN", (1, 0), (1, 0), "RIGHT"),
                ("TOPPADDING", (0, 0), (-1, -1), 10),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 10)
            ])
        )

        story.append(total_table)
        story.append(Spacer(1, 15 * mm))

        # Footer
        footer_style = ParagraphStyle(
            "InvoiceFooter",
            parent=styles["Normal"],
            alignment=TA_CENTER,
            fontSize=10,
            textColor=colors.grey
        )

        story.append(
            Paragraph(
                "Thank you for your purchase!",
                footer_style
            )
        )

        document.build(story)

        return file_path