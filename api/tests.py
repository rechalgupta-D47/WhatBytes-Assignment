from django.urls import reverse
from django.contrib.auth.models import User
from rest_framework.test import APITestCase
from rest_framework import status

class SmokeTest(APITestCase):
    def setUp(self):
        self.user = User.objects.create_user(username='u@example.com', email='u@example.com', password='secret1234')

    def test_register_and_login(self):
        # register
        r = self.client.post('/api/auth/register/', {'name':'Bob Test','email':'b@example.com','password':'secret1234'}, format='json')
        self.assertEqual(r.status_code, status.HTTP_201_CREATED)
        # login
        r = self.client.post('/api/auth/login/', {'email':'b@example.com','password':'secret1234'}, format='json')
        self.assertEqual(r.status_code, status.HTTP_200_OK)
        self.assertIn('access', r.data)

    def test_patients_flow(self):
        # login existing
        r = self.client.post('/api/auth/login/', {'email':'u@example.com','password':'secret1234'}, format='json')
        token = r.data['access']
        self.client.credentials(HTTP_AUTHORIZATION=f'Bearer {token}')
        # create patient
        r = self.client.post('/api/patients/', {'name':'Alice','age':30,'gender':'Female','address':'123 Street'}, format='json')
        self.assertEqual(r.status_code, status.HTTP_201_CREATED)
        pid = r.data['id']
        # list my patients
        r = self.client.get('/api/patients/')
        self.assertEqual(r.status_code, status.HTTP_200_OK)
        # get detail
        r = self.client.get(f'/api/patients/{pid}/')
        self.assertEqual(r.status_code, status.HTTP_200_OK)
