from django.test import TestCase
from rest_framework.test import APIClient
from rest_framework import status
from accounts.models import User
from customers.models import Customer


class APITests(TestCase):
    def setUp(self):
        self.client = APIClient()
        self.user = User.objects.create_user(
            username='api_user',
            email='api@test.com',
            password='password123',
            role=User.Role.SALES_REP
        )
        self.other_rep = User.objects.create_user(
            username='api_other_rep',
            email='other@test.com',
            password='password123',
            role=User.Role.SALES_REP
        )
        self.manager = User.objects.create_user(
            username='api_manager',
            email='manager@test.com',
            password='password123',
            role=User.Role.MANAGER
        )
        self.customer = Customer.objects.create(
            name='API Test Corp',
            email='api@corp.com',
            assigned_to=self.user
        )
        self.other_customer = Customer.objects.create(
            name='Other Rep Corp',
            email='other@corp.com',
            assigned_to=self.other_rep
        )

    def test_unauthenticated_api_access(self):
        response = self.client.get('/api/customers/')
        self.assertIn(response.status_code, [status.HTTP_401_UNAUTHORIZED, status.HTTP_403_FORBIDDEN])

    def test_sales_rep_api_is_scoped_and_cannot_delete(self):
        self.client.force_authenticate(user=self.user)
        response = self.client.get('/api/customers/')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['count'], 1)
        self.assertEqual(response.data['results'][0]['name'], 'API Test Corp')

        # Sales rep cannot delete
        del_resp = self.client.delete(f'/api/customers/{self.customer.pk}/')
        self.assertEqual(del_resp.status_code, status.HTTP_403_FORBIDDEN)

        # Sales rep cannot reassign to another user via PATCH
        patch_resp = self.client.patch(
            f'/api/customers/{self.customer.pk}/',
            {'assigned_to': self.other_rep.pk},
            format='json'
        )
        self.assertEqual(patch_resp.status_code, status.HTTP_200_OK)
        self.customer.refresh_from_db()
        self.assertEqual(self.customer.assigned_to, self.user)

    def test_manager_api_sees_all_and_can_delete(self):
        self.client.force_authenticate(user=self.manager)
        response = self.client.get('/api/customers/')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['count'], 2)

        del_resp = self.client.delete(f'/api/customers/{self.other_customer.pk}/')
        self.assertEqual(del_resp.status_code, status.HTTP_204_NO_CONTENT)
        self.assertFalse(Customer.objects.filter(pk=self.other_customer.pk).exists())
