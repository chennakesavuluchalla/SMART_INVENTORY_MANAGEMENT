
from repositories.inventory_report_repository import InventoryReportRepository


class InventoryReportService:

    def __init__(self):
        self.inventory_report_repository = InventoryReportRepository()

    def get_current_stock_report(self):
        return self.inventory_report_repository.get_current_stock_report()

    def get_low_stock_report(self):
        return self.inventory_report_repository.get_low_stock_report()

    def get_out_of_stock_report(self):
        return self.inventory_report_repository.get_out_of_stock_report()

    def get_inventory_valuation_report(self):
        return self.inventory_report_repository.get_inventory_valuation_report()

    def get_stock_movement_report(self):
        return self.inventory_report_repository.get_stock_movement_report()

    def get_inventory_adjustment_report(self):
        return self.inventory_report_repository.get_inventory_adjustment_report()
