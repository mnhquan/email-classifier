import unittest
from src.classifier.rule_based import classify

class ClassifierTests(unittest.TestCase):
    def test_interview_beat_ad_footer(self):
        email = {"subject" : "MỜI   PHỎNG VẤN", "body": "Giảm giá 50%"}
        self.assertEqual(classify(email), "Important")

    def test_partner(self):
        self.assertEqual(classify({"sender":"partner@studio.example"}), "Important")

    def test_social_notification(self):
        self.assertEqual(classify({"subject": "An đã thích bài viết"}), "Spam")

    def test_order_without_body(self):
        self.assertEqual(classify({"subject": "Đơn hàng đã giao"}), "Normal")

    def test_renewal_wording(self):
        email = {"body": "Ngày mai chúng tôi sẽ thu phí tháng tiếp theo."}
        self.assertEqual(classify(email), "Important")

    def test_free_shipping_ad(self):
        email = {"subject": "Flash sale", "body": "Miễn phí vận chuyển"}
        self.assertEqual(classify(email), "Spam")

