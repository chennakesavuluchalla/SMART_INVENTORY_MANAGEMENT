from datetime import datetime
from repositories.sales_report_repository import SalesReportRepository


class SalesReportService:

    def __init__(self):
        self.report_repository = SalesReportRepository()

    def get_daily_sales_summary(self, report_date):

        if isinstance(report_date, str):
            try:
                report_date = datetime.strptime(
                    report_date, "%Y-%m-%d"
                ).date()
            except ValueError:
                raise ValueError("Invalid date. Use YYYY-MM-DD.")

        elif not hasattr(report_date, "year"):
            raise ValueError("Invalid report date.")

        return self.report_repository.get_daily_sales_summary(
            report_date
        )

    def get_monthly_sales_summary(self, year, month):

        if not isinstance(year, int) or isinstance(year, bool):
            raise ValueError("Year must be an integer.")

        if not isinstance(month, int) or isinstance(month, bool):
            raise ValueError("Month must be an integer.")

        if year < 2000 or year > 9999:
            raise ValueError("Invalid year.")

        if month < 1 or month > 12:
            raise ValueError("Month must be between 1 and 12.")

        return self.report_repository.get_monthly_sales_summary(
            year, month
        )

    def get_yearly_sales_summary(self, year):

        if not isinstance(year, int) or isinstance(year, bool):
            raise ValueError("Year must be an integer.")

        if year < 2000 or year > 9999:
            raise ValueError("Invalid year.")

        return self.report_repository.get_yearly_sales_summary(
            year
        )

    def get_product_wise_sales_report(self):
        return self.report_repository.get_product_wise_sales_report()

    def get_payment_method_report(self):
        return self.report_repository.get_payment_method_report()

    def get_sales_return_summary(self):
        return self.report_repository.get_sales_return_summary()

    def get_net_sales_summary(self):
        return self.report_repository.get_net_sales_summary()
