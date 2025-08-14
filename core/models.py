from django.db import models
from django.contrib.auth.models import User
import os
import uuid

class APKFile(models.Model):
    """Model to store uploaded APK files"""
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    user = models.ForeignKey(User, on_delete=models.CASCADE, null=True, blank=True)
    file = models.FileField(upload_to='apks/')
    filename = models.CharField(max_length=255)
    file_size = models.BigIntegerField()
    upload_date = models.DateTimeField(auto_now_add=True)
    package_name = models.CharField(max_length=255, blank=True, null=True)
    app_name = models.CharField(max_length=255, blank=True, null=True)
    version_name = models.CharField(max_length=100, blank=True, null=True)
    version_code = models.CharField(max_length=50, blank=True, null=True)
    
    def __str__(self):
        return f"{self.filename} - {self.upload_date}"
    
    def get_file_size_mb(self):
        return round(self.file_size / (1024 * 1024), 2)

class Scan(models.Model):
    """Model to track security scans"""
    SCAN_STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('running', 'Running'),
        ('completed', 'Completed'),
        ('failed', 'Failed'),
    ]
    
    RISK_LEVEL_CHOICES = [
        ('low', 'Low'),
        ('medium', 'Medium'),
        ('high', 'High'),
        ('critical', 'Critical'),
    ]
    
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    apk_file = models.ForeignKey(APKFile, on_delete=models.CASCADE)
    user = models.ForeignKey(User, on_delete=models.CASCADE, null=True, blank=True)
    tool_used = models.CharField(max_length=50)  # mobsf, frida, objection, zap, burp
    status = models.CharField(max_length=20, choices=SCAN_STATUS_CHOICES, default='pending')
    risk_level = models.CharField(max_length=20, choices=RISK_LEVEL_CHOICES, blank=True, null=True)
    scan_date = models.DateTimeField(auto_now_add=True)
    completed_date = models.DateTimeField(blank=True, null=True)
    scan_duration = models.DurationField(blank=True, null=True)
    
    def __str__(self):
        return f"{self.apk_file.filename} - {self.tool_used} - {self.status}"

class ScanResult(models.Model):
    """Model to store detailed scan results"""
    scan = models.ForeignKey(Scan, on_delete=models.CASCADE)
    vulnerability_type = models.CharField(max_length=100)
    severity = models.CharField(max_length=20)  # low, medium, high, critical
    description = models.TextField()
    location = models.CharField(max_length=500, blank=True, null=True)
    recommendation = models.TextField(blank=True, null=True)
    cwe_id = models.CharField(max_length=20, blank=True, null=True)
    
    def __str__(self):
        return f"{self.scan} - {self.vulnerability_type}"

class ToolInfo(models.Model):
    """Model to store information about security tools"""
    name = models.CharField(max_length=100)
    description = models.TextField()
    website = models.URLField(blank=True, null=True)
    documentation = models.URLField(blank=True, null=True)
    icon = models.CharField(max_length=100, blank=True, null=True)
    
    def __str__(self):
        return self.name
