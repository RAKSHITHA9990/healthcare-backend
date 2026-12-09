from django.contrib.auth import get_user_model
from rest_framework import status
from rest_framework.test import APITestCase

from .models import Doctor, Patient, PatientDoctorMapping

User = get_user_model()


class HealthcareAPITestSuite(APITestCase):
    def setUp(self):
        self.register_url = '/api/auth/register/'
        self.login_url = '/api/auth/login/'
        self.patients_url = '/api/patients/'
        self.doctors_url = '/api/doctors/'
        self.mappings_url = '/api/mappings/'

        self.user = User.objects.create_user(
            email='doctor_admin@example.com',
            name='Admin User',
            password='strongpassword123',
        )
        login_res = self.client.post(
            self.login_url,
            {'email': 'doctor_admin@example.com', 'password': 'strongpassword123'},
            format='json',
        )
        self.access_token = login_res.data['access']

    def auth_headers(self):
        self.client.credentials(HTTP_AUTHORIZATION=f'Bearer {self.access_token}')

    def test_auth_register_and_login(self):
        res = self.client.post(
            self.register_url,
            {'name': 'New User', 'email': 'new@example.com', 'password': 'password123'},
            format='json',
        )
        self.assertEqual(res.status_code, status.HTTP_201_CREATED)

        login_res = self.client.post(
            self.login_url,
            {'email': 'new@example.com', 'password': 'password123'},
            format='json',
        )
        self.assertEqual(login_res.status_code, status.HTTP_200_OK)
        self.assertIn('access', login_res.data)

    def test_unauthenticated_access_blocked(self):
        res = self.client.get(self.patients_url)
        self.assertEqual(res.status_code, status.HTTP_401_UNAUTHORIZED)

    def test_patient_crud_and_user_isolation(self):
        self.auth_headers()

        create_res = self.client.post(
            self.patients_url,
            {
                'name': 'Rohan Sharma',
                'age': 42,
                'gender': 'Male',
                'phone': '9988776655',
                'address': 'Bengaluru',
                'medical_history': 'Hypertension',
            },
            format='json',
        )
        self.assertEqual(create_res.status_code, status.HTTP_201_CREATED)
        patient_id = create_res.data['id']

        other_user = User.objects.create_user(
            email='other@example.com', name='Other', password='password123'
        )
        Patient.objects.create(
            created_by=other_user,
            name='Private Patient',
            age=30,
            gender='Female',
            phone='9000000000',
        )

        list_res = self.client.get(self.patients_url)
        self.assertEqual(list_res.status_code, status.HTTP_200_OK)
        self.assertEqual(len(list_res.data), 1)

        detail_res = self.client.get(f'{self.patients_url}{patient_id}/')
        self.assertEqual(detail_res.status_code, status.HTTP_200_OK)

        update_res = self.client.put(
            f'{self.patients_url}{patient_id}/',
            {
                'name': 'Rohan Sharma',
                'age': 43,
                'gender': 'Male',
                'phone': '9988776655',
                'address': 'Indiranagar, Bengaluru',
                'medical_history': 'Controlled hypertension',
            },
            format='json',
        )
        self.assertEqual(update_res.status_code, status.HTTP_200_OK)
        self.assertEqual(update_res.data['age'], 43)

        del_res = self.client.delete(f'{self.patients_url}{patient_id}/')
        self.assertEqual(del_res.status_code, status.HTTP_204_NO_CONTENT)

    def test_doctor_crud(self):
        self.auth_headers()

        create_res = self.client.post(
            self.doctors_url,
            {
                'name': 'Ananya Kulkarni',
                'specialization': 'Neurology',
                'email': 'ananya@hospital.com',
                'phone': '9111222333',
                'experience_years': 8,
            },
            format='json',
        )
        self.assertEqual(create_res.status_code, status.HTTP_201_CREATED)
        doctor_id = create_res.data['id']

        list_res = self.client.get(self.doctors_url)
        self.assertEqual(list_res.status_code, status.HTTP_200_OK)
        self.assertEqual(len(list_res.data), 1)

        get_res = self.client.get(f'{self.doctors_url}{doctor_id}/')
        self.assertEqual(get_res.status_code, status.HTTP_200_OK)

        put_res = self.client.put(
            f'{self.doctors_url}{doctor_id}/',
            {
                'name': 'Ananya Kulkarni',
                'specialization': 'Neurology',
                'email': 'ananya@hospital.com',
                'phone': '9111222333',
                'experience_years': 9,
            },
            format='json',
        )
        self.assertEqual(put_res.status_code, status.HTTP_200_OK)
        self.assertEqual(put_res.data['experience_years'], 9)

        del_res = self.client.delete(f'{self.doctors_url}{doctor_id}/')
        self.assertEqual(del_res.status_code, status.HTTP_204_NO_CONTENT)

    def test_patient_doctor_mapping_flow(self):
        self.auth_headers()

        patient = Patient.objects.create(
            created_by=self.user,
            name='Kavita Menon',
            age=29,
            gender='Female',
            phone='9444555666',
        )
        doctor = Doctor.objects.create(
            name='Vikram Shetty',
            specialization='Orthopedics',
            email='vikram@hospital.com',
            phone='9777888999',
            experience_years=12,
        )

        map_res = self.client.post(
            self.mappings_url,
            {'patient': patient.id, 'doctor': doctor.id, 'notes': 'Knee evaluation'},
            format='json',
        )
        self.assertEqual(map_res.status_code, status.HTTP_201_CREATED)
        mapping_id = map_res.data['id']

        dup_res = self.client.post(
            self.mappings_url,
            {'patient': patient.id, 'doctor': doctor.id},
            format='json',
        )
        self.assertEqual(dup_res.status_code, status.HTTP_400_BAD_REQUEST)

        all_res = self.client.get(self.mappings_url)
        self.assertEqual(all_res.status_code, status.HTTP_200_OK)

        patient_docs_res = self.client.get(f'{self.mappings_url}{patient.id}/')
        self.assertEqual(patient_docs_res.status_code, status.HTTP_200_OK)
        self.assertEqual(len(patient_docs_res.data['assigned_doctors']), 1)

        del_res = self.client.delete(f'{self.mappings_url}{mapping_id}/')
        self.assertEqual(del_res.status_code, status.HTTP_200_OK)
        self.assertEqual(PatientDoctorMapping.objects.count(), 0)