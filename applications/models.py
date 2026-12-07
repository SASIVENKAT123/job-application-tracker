from django.db import models

# Create your models here.
class JobApplication(models.Model):
    status_choices = [
        ('APPLIED','Applied'),('INTERVIEW','Interview'),('REJECTED','Rejected')]
    company_name =models.CharField(max_length = 100, null = False)
    job_role = models.CharField(max_length = 100,null = False)
    job_location = models.CharField(max_length = 100,null=False)
    status = models.CharField(max_length = 100, choices=status_choices,default='APPLIED')
    applied_date = models.DateField()
    job_url = models.URLField()
    notes = models.TextField(blank = True)


    def __str__(self):
        return self.company_name


