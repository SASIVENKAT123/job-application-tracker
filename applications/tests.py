from django.test import TestCase

# Create your tests here.
from rest_framework.test import APITestCase
from rest_framework import status
from django.urls import reverse
from .models import JobApplication


class JobApplicationAPITest(APITestCase):

    def setUp(self):
        self.job = JobApplication.objects.create(
            company_name = "Google",
            job_role="Backend Developer",
            job_location="Banglore",
            status="Applied",
            applied_date="2026-11-07",
            job_url="https://google.com",
            notes="Django Developer"
        )

        self.list_url = reverse('job_list')
        self.detail_url = reverse(
            'job_detail',
            kwargs={'job_id':self.job.id}
        )

    def test_list_jobs(self):
        response = self.client.get(self.list_url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)

    def test_retrieve_job(self):
        response = self.client.get(self.detail_url)
        self.assertEqual(response.status_code,status.HTTP_200_OK)



    def test_create_job(self):
        payload = {
            "company_name":"Amazon",
            "job_role":"Python Dev",
            "job_location":"Bengaluru",
            "status":"APPLIED",
            "applied_date":"2026-12-07",
            "job_url":"https://amazon.com",
            "notes":"Backend developer"
        }

        response = self.client.post(self.list_url,payload)
        print(response.data)
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)


    def test_update_job(self):
        payload={
            "company_name":"Google updated",
            "job_role":"Backend developer",
            "job_location":"Banglore",
            "status":"INTERVIEW",
            "applied_date":"2026-12-07",
            "job_url":"https://google.com",
            "notes":"Updated"
        }

        response= self.client.put(
            self.detail_url, payload
        )

        self.assertEqual(response.status_code,status.HTTP_200_OK)

    def test_partial_update_job(self):
        payload={
            "status":"INTERVIEW"
        }

        response= self.client.patch(self.detail_url, payload)

        self.assertEqual(response.status_code, status.HTTP_200_OK)


    def test_delete_job(self):
        response=self.client.delete(self.detail_url)

        self.assertEqual(response.status_code,status.HTTP_204_NO_CONTENT)


    def test_invalid_job_creation(self):
        payload={
            "comapny_name":"Invalid company",
            "job_role":"Dev",
            "job_location":"Bengaluru",
            "status":"Invalid",
            "applied_date":"2026-12-01",
            "job_url":"https://ex.com"
        }

        response= self.client.post(self.list_url,payload)
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)