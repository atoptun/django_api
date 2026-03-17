from django.test import TestCase
from django.urls import reverse

# Create your tests here.

class PingApiTest(TestCase):
    def test_ping_endpoint(self):
        url = reverse('ping')
        resp = self.client.get(url)
        self.assertEqual(resp.status_code, 200)
        self.assertEqual(resp.json(), {'message': 'Pong!'})




