from django.test import TestCase, Client
from django.urls import reverse
from accounts.models import User
from customers.models import Customer, Contact


class CustomerModelTest(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username='rep',
            email='rep@test.com',
            password='password123',
            role=User.Role.SALES_REP
        )
        self.other_rep = User.objects.create_user(
            username='rep2',
            email='rep2@test.com',
            password='password123',
            role=User.Role.SALES_REP
        )
        self.manager = User.objects.create_user(
            username='mgr',
            email='mgr@test.com',
            password='password123',
            role=User.Role.MANAGER
        )
        self.customer = Customer.objects.create(
            name='Test Acme Corp',
            email='contact@acmetest.com',
            company='Acme Corp',
            assigned_to=self.user
        )
        self.other_customer = Customer.objects.create(
            name='Other Globex Corp',
            email='contact@globex.com',
            company='Globex Corp',
            assigned_to=self.other_rep
        )
        self.contact = Contact.objects.create(
            customer=self.customer,
            first_name='John',
            last_name='Doe',
            email='john@acmetest.com',
            is_primary=True
        )

    def test_customer_creation(self):
        self.assertEqual(Customer.objects.count(), 2)
        self.assertEqual(self.customer.contacts.count(), 1)
        self.assertEqual(str(self.customer), "Test Acme Corp (Acme Corp)")

    def test_sales_rep_scoped_access_and_no_delete(self):
        client = Client()
        client.login(username='rep', password='password123')

        list_resp = client.get(reverse('customer-list'))
        self.assertEqual(list_resp.status_code, 200)
        self.assertContains(list_resp, 'Test Acme Corp')
        self.assertNotContains(list_resp, 'Other Globex Corp')

        # Cannot view or edit another rep's customer
        self.assertEqual(client.get(reverse('customer-detail', kwargs={'pk': self.other_customer.pk})).status_code, 403)
        self.assertEqual(client.get(reverse('customer-update', kwargs={'pk': self.other_customer.pk})).status_code, 403)

        # Cannot delete even own customer
        self.assertEqual(client.post(reverse('customer-delete', kwargs={'pk': self.customer.pk})).status_code, 403)
        self.assertTrue(Customer.objects.filter(pk=self.customer.pk).exists())

        # Dashboard shows only 1 customer
        dash_resp = client.get(reverse('dashboard'))
        self.assertEqual(dash_resp.context['total_customers'], 1)
        self.assertFalse(dash_resp.context['is_manager_view'])

    def test_manager_sees_all_can_reassign_and_delete(self):
        client = Client()
        client.login(username='mgr', password='password123')

        list_resp = client.get(reverse('customer-list'))
        self.assertEqual(list_resp.status_code, 200)
        self.assertContains(list_resp, 'Test Acme Corp')
        self.assertContains(list_resp, 'Other Globex Corp')

        # Dashboard shows all 2 customers
        dash_resp = client.get(reverse('dashboard'))
        self.assertEqual(dash_resp.context['total_customers'], 2)
        self.assertTrue(dash_resp.context['is_manager_view'])

        # Manager can reassign customer to another rep
        update_resp = client.post(reverse('customer-update', kwargs={'pk': self.customer.pk}), {
            'name': self.customer.name,
            'email': self.customer.email,
            'phone': '',
            'company': self.customer.company,
            'address': '',
            'status': self.customer.status,
            'assigned_to': self.other_rep.pk,
        })
        self.assertEqual(update_resp.status_code, 302)
        self.customer.refresh_from_db()
        self.assertEqual(self.customer.assigned_to, self.other_rep)

        # Manager can delete customer
        del_resp = client.post(reverse('customer-delete', kwargs={'pk': self.other_customer.pk}))
        self.assertEqual(del_resp.status_code, 302)
        self.assertFalse(Customer.objects.filter(pk=self.other_customer.pk).exists())
