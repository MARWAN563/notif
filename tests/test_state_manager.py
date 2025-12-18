import unittest
import os
import time
from modules.state_manager import StateManager

class TestStateManager(unittest.TestCase):
    def setUp(self):
        self.db_path = 'test_monitor_state.db'
        self.state_manager = StateManager(db_path=self.db_path)

    def tearDown(self):
        self.state_manager.close()
        if os.path.exists(self.db_path):
            os.remove(self.db_path)

    def test_initial_last_checked_timestamp_is_none(self):
        self.assertIsNone(self.state_manager.get_last_checked_timestamp())

    def test_update_and_get_last_checked_timestamp(self):
        timestamp = time.time()
        self.state_manager.update_last_checked_timestamp(timestamp)
        retrieved_timestamp = self.state_manager.get_last_checked_timestamp()
        self.assertAlmostEqual(timestamp, retrieved_timestamp, places=3)

    def test_log_notification(self):
        message_id = "test_msg_1"
        alert_type = "suspension"
        self.state_manager.log_notification(message_id, alert_type)
        self.assertTrue(self.state_manager.was_notification_sent(message_id))

    def test_was_notification_sent_false(self):
        self.assertFalse(self.state_manager.was_notification_sent("non_existent_msg"))

    def test_was_notification_sent_true(self):
        message_id = "test_msg_2"
        alert_type = "stoppage"
        self.state_manager.log_notification(message_id, alert_type)
        self.assertTrue(self.state_manager.was_notification_sent(message_id))

    def test_logging_multiple_notifications(self):
        self.state_manager.log_notification("msg_a", "type_x")
        self.state_manager.log_notification("msg_b", "type_y")
        self.assertTrue(self.state_manager.was_notification_sent("msg_a"))
        self.assertTrue(self.state_manager.was_notification_sent("msg_b"))
        self.assertFalse(self.state_manager.was_notification_sent("msg_c"))

if __name__ == '__main__':
    unittest.main()
