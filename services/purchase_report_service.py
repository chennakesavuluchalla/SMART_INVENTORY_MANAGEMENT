
from datetime import date

from repositories.purchase_report_repository import (
    PurchaseReportRepository
)


class PurchaseReportService:

    def __init__(self):
        self.purchase_report_repository = PurchaseReportRepository()

    def get_daily_purchase_summary(self, report_date):
        if isinstance(report_date, str):
            try:
                report_date = date.fromisoformat(report_date)
            except ValueError:
                raise ValueError("Invalid date format. Use YYYY-MM-DD.")

        if not isinstance(report_date, date):
            raise ValueError("A valid report date is required.")

        return self.purchase_report_repository.get_daily_purchase_summary(
            report_date
        )

    def get_monthly_purchase_summary(self, year, month):
        if isinstance(year, bool) or not isinstance(year, int):
            raise ValueError("Year must be an integer.")

        if year < 2000 or year > 2100:
            raise ValueError("Year must be between 2000 and 2100.")

        if isinstance(month, bool) or not isinstance(month, int):
            raise ValueError("Month must be an integer.")

        if month < 1 or month > 12:
            raise ValueError("Month must be between 1 and 12.")

        return self.purchase_report_repository.get_monthly_purchase_summary(
            year, month
        )

    def get_yearly_purchase_summary(self, year):
        if isinstance(year, bool) or not isinstance(year, int):
            raise ValueError("Year must be an integer.")

        if year < 2000 or year > 2100:
            raise ValueError("Year must be between 2000 and 2100.")

        return self.purchase_report_repository.get_yearly_purchase_summary(
            year
        )

    def get_product_wise_purchase_report(self):
        return self.purchase_report_repository.get_product_wise_purchase_report()

    def get_supplier_wise_purchase_report(self):
        return self.purchase_report_repository.get_supplier_wise_purchase_report()

    def get_purchase_status_summary(self):
        return self.purchase_report_repository.get_purchase_status_summary()
