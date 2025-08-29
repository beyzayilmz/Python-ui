from flask import Flask, render_template
import unittest

class TestUI(unittest.TestCase):
    def setUp(self):
        self.app = Flask(__name__)
        self.app.config['TESTING'] = True
        self.client = self.app.test_client()

    def test_index_page(self):
        response = self.client.get('/')
        self.assertEqual(response.status_code, 200)
        self.assertIn(b'Welcome to the Diet App', response.data)

    def test_meal_card_component(self):
        response = self.client.get('/meal_card')
        self.assertEqual(response.status_code, 200)
        self.assertIn(b'Meal Information', response.data)

if __name__ == '__main__':
    unittest.main()