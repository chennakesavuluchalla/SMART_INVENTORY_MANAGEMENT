class AuditLog:

    def __init__(
        self,
        log_id,
        user_id,
        action,
        table_name,
        record_id,
        old_values,
        new_values,
        ip_address,
        action_time
    ):

        self.log_id = log_id
        self.user_id = user_id
        self.action = action
        self.table_name = table_name
        self.record_id = record_id
        self.old_values = old_values
        self.new_values = new_values
        self.ip_address = ip_address
        self.action_time = action_time

    def get_log_details(self):

        return {
            "log_id": self.log_id,
            "user_id": self.user_id,
            "action": self.action,
            "table_name": self.table_name,
            "record_id": self.record_id,
            "old_values": self.old_values,
            "new_values": self.new_values,
            "ip_address": self.ip_address,
            "action_time": self.action_time
        }
