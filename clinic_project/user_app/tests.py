import re

from django.core import mail
from django.core.cache import cache
from django.test import TestCase, override_settings
from rest_framework.test import APIClient
from rest_framework_simplejwt.tokens import RefreshToken

from .models import User


@override_settings(EMAIL_BACKEND='django.core.mail.backends.locmem.EmailBackend')
class UserVerificationApiTests(TestCase):
    def setUp(self):
        cache.clear()
        self.client = APIClient()

    def test_email_code_can_be_verified_once(self):
        response = self.client.post(
            '/api/user-sign/',
            {'email': 'patient@example.com'},
            format='json',
        )
        self.assertEqual(response.status_code, 201)
        code = re.search(r'\b\d{4}\b', mail.outbox[0].body).group()

        response = self.client.post(
            '/api/user-verify/',
            {'email': 'patient@example.com', 'code': code},
            format='json',
        )
        self.assertEqual(response.status_code, 201)
        self.assertIn('access', response.data)
        self.assertTrue(User.objects.filter(email='patient@example.com').exists())

        response = self.client.post(
            '/api/user-verify/',
            {'email': 'patient@example.com', 'code': code},
            format='json',
        )
        self.assertEqual(response.status_code, 400)

    def test_me_requires_and_accepts_jwt(self):
        user = User.objects.create_user(
            email='patient@example.com',
            username='patient',
            password='safe-test-password',
        )
        self.assertEqual(self.client.get('/api/user-sign/me/').status_code, 401)

        token = str(RefreshToken.for_user(user).access_token)
        self.client.credentials(HTTP_AUTHORIZATION=f'Bearer {token}')
        response = self.client.get('/api/user-sign/me/')

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.data['email'], user.email)

    def test_verification_request_is_rate_limited(self):
        payload = {'email': 'patient@example.com'}
        self.assertEqual(
            self.client.post('/api/user-sign/', payload, format='json').status_code,
            201,
        )
        self.assertEqual(
            self.client.post('/api/user-sign/', payload, format='json').status_code,
            429,
        )
