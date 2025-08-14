from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.http import JsonResponse, HttpResponse
from django.views.decorators.csrf import csrf_exempt
from django.core.files.storage import default_storage
from django.utils import timezone
from .models import APKFile, Scan, ScanResult, ToolInfo
import os
import json
import subprocess
import threading
import time
from datetime import datetime

def index(request):
    """Dashboard view"""
    if request.user.is_authenticated:
        # Get user's recent scans
        recent_scans = Scan.objects.filter(user=request.user).order_by('-scan_date')[:5]
        total_apks = APKFile.objects.filter(user=request.user).count()
        completed_scans = Scan.objects.filter(user=request.user, status='completed').count()
        
        context = {
            'recent_scans': recent_scans,
            'total_apks': total_apks,
            'completed_scans': completed_scans,
        }
    else:
        context = {}
    
    return render(request, 'core/index.html', context)

@login_required
def upload(request):
    """Handle APK file upload"""
    if request.method == 'POST':
        try:
            apk_file = request.FILES.get('apkFile')
            selected_tools = request.POST.getlist('tools')
            
            if not apk_file:
                messages.error(request, 'Please select an APK file.')
                return render(request, 'core/upload.html')
            
            if not apk_file.name.endswith('.apk'):
                messages.error(request, 'Please upload a valid APK file.')
                return render(request, 'core/upload.html')
            
            if not selected_tools:
                messages.error(request, 'Please select at least one tool for analysis.')
                return render(request, 'core/upload.html')
            
            # Save APK file
            apk = APKFile.objects.create(
                user=request.user,
                file=apk_file,
                filename=apk_file.name,
                file_size=apk_file.size
            )
            
            # Create scan objects for each selected tool
            for tool in selected_tools:
                Scan.objects.create(
                    apk_file=apk,
                    user=request.user,
                    tool_used=tool,
                    status='pending'
                )
            #TODO:: -> create apk file in the media path 
            #TODO:: -> start scanning 
            messages.success(request, f'APK uploaded successfully! {len(selected_tools)} scan(s) queued.')
            return redirect('core:apps')
            
        except Exception as e:
            messages.error(request, f'Error uploading file: {str(e)}')
    
    return render(request, 'core/upload.html')

def login_view(request):
    """Handle user login"""
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            messages.success(request, f'Welcome back, {user.username}!')
            return redirect('core:index')
        else:
            messages.error(request, 'Invalid username or password.')
    
    return render(request, "core/login.html")

def register_view(request):
    """Handle user registration"""
    if request.method == 'POST':
        username = request.POST.get('username')
        email = request.POST.get('email')
        password1 = request.POST.get('password1')
        password2 = request.POST.get('password2')
        
        if password1 != password2:
            messages.error(request, 'Passwords do not match.')
            return render(request, "core/register.html")
        
        try:
            from django.contrib.auth.models import User
            user = User.objects.create_user(username=username, email=email, password=password1)
            login(request, user)
            messages.success(request, f'Account created successfully! Welcome, {username}!')
            return redirect('core:index')
        except Exception as e:
            messages.error(request, f'Error creating account: {str(e)}')
    
    return render(request, "core/register.html")

@login_required
def apps_view(request):
    """Display user's uploaded APKs and scan results"""
    apks = APKFile.objects.filter(user=request.user).order_by('-upload_date')
    scans = Scan.objects.filter(user=request.user).order_by('-scan_date')
    
    context = {
        'apks': apks,
        'scans': scans,
    }
    return render(request, "core/apps.html", context)

def policy_view(request):
    """Display security policy"""
    return render(request, "core/policy.html")

def burpsuite_info(request):
    """Display Burp Suite information"""
    return render(request, "core/tools/burpsuitinfo.html")

def frida_info(request):
    """Display Frida information"""
    return render(request, "core/tools/fridainfo.html")

def mobsf_info(request):
    """Display MobSF information"""
    return render(request, "core/tools/mobSFinfo.html")

def objection_info(request):
    """Display Objection information"""
    return render(request, "core/tools/objectioninfo.html")

def zap_info(request):
    """Display ZAP information"""
    return render(request, "core/tools/zapinfo.html")

@login_required
def logout_view(request):
    """Handle user logout"""
    logout(request)
    messages.success(request, 'You have been logged out successfully.')
    return redirect('core:index')

@login_required
def scan_detail(request, scan_id):
    """Display detailed scan results"""
    scan = get_object_or_404(Scan, id=scan_id, user=request.user)
    results = ScanResult.objects.filter(scan=scan)
    
    context = {
        'scan': scan,
        'results': results,
    }
    return render(request, 'core/scan_detail.html', context)

@csrf_exempt
def start_scan(request, scan_id):
    """Start a scan (API endpoint)"""
    if request.method == 'POST':
        try:
            scan = get_object_or_404(Scan, id=scan_id)
            scan.status = 'running'
            scan.save()
            
            # Start scan in background thread
            thread = threading.Thread(target=run_scan, args=(scan,))
            thread.daemon = True
            thread.start()
            
            return JsonResponse({'status': 'success', 'message': 'Scan started'})
        except Exception as e:
            return JsonResponse({'status': 'error', 'message': str(e)})
    
    return JsonResponse({'status': 'error', 'message': 'Invalid request method'})

def run_scan(scan):
    """Run the actual security scan"""
    try:
        start_time = timezone.now()
        
        # Simulate scan process (replace with actual tool integration)
        time.sleep(5)  # Simulate processing time
        
        # Create sample results based on tool
        if scan.tool_used == 'mobsf':
            create_sample_mobsf_results(scan)
        elif scan.tool_used == 'frida':
            create_sample_frida_results(scan)
        elif scan.tool_used == 'objection':
            create_sample_objection_results(scan)
        elif scan.tool_used == 'zap':
            create_sample_zap_results(scan)
        elif scan.tool_used == 'burp':
            create_sample_burp_results(scan)
        
        # Update scan status
        scan.status = 'completed'
        scan.completed_date = timezone.now()
        scan.scan_duration = scan.completed_date - start_time
        scan.risk_level = 'medium'  # This would be calculated based on results
        scan.save()
        
    except Exception as e:
        scan.status = 'failed'
        scan.save()
        print(f"Scan failed: {str(e)}")

def create_sample_mobsf_results(scan):
    """Create sample MobSF scan results"""
    sample_results = [
        {
            'vulnerability_type': 'Insecure Data Storage',
            'severity': 'high',
            'description': 'The app stores sensitive data in unencrypted format',
            'location': 'SharedPreferences',
            'recommendation': 'Use encrypted storage for sensitive data',
            'cwe_id': 'CWE-311'
        },
        {
            'vulnerability_type': 'Weak Cryptography',
            'severity': 'medium',
            'description': 'App uses weak encryption algorithms',
            'location': 'CryptoUtils.java',
            'recommendation': 'Use strong encryption algorithms like AES-256',
            'cwe_id': 'CWE-327'
        }
    ]
    
    for result in sample_results:
        ScanResult.objects.create(
            scan=scan,
            **result
        )

def create_sample_frida_results(scan):
    """Create sample Frida scan results"""
    sample_results = [
        {
            'vulnerability_type': 'Runtime Manipulation',
            'severity': 'medium',
            'description': 'App can be manipulated at runtime',
            'location': 'MainActivity',
            'recommendation': 'Implement anti-tampering measures',
            'cwe_id': 'CWE-693'
        }
    ]
    
    for result in sample_results:
        ScanResult.objects.create(
            scan=scan,
            **result
        )

def create_sample_objection_results(scan):
    """Create sample Objection scan results"""
    sample_results = [
        {
            'vulnerability_type': 'SSL Pinning Bypass',
            'severity': 'high',
            'description': 'SSL certificate pinning can be bypassed',
            'location': 'NetworkSecurityConfig',
            'recommendation': 'Implement stronger SSL pinning',
            'cwe_id': 'CWE-295'
        }
    ]
    
    for result in sample_results:
        ScanResult.objects.create(
            scan=scan,
            **result
        )

def create_sample_zap_results(scan):
    """Create sample ZAP scan results"""
    sample_results = [
        {
            'vulnerability_type': 'SQL Injection',
            'severity': 'critical',
            'description': 'SQL injection vulnerability detected',
            'location': 'LoginActivity',
            'recommendation': 'Use parameterized queries',
            'cwe_id': 'CWE-89'
        }
    ]
    
    for result in sample_results:
        ScanResult.objects.create(
            scan=scan,
            **result
        )

def create_sample_burp_results(scan):
    """Create sample Burp Suite scan results"""
    sample_results = [
        {
            'vulnerability_type': 'Cross-Site Scripting',
            'severity': 'high',
            'description': 'XSS vulnerability in web view',
            'location': 'WebViewActivity',
            'recommendation': 'Sanitize user input',
            'cwe_id': 'CWE-79'
        }
    ]
    
    for result in sample_results:
        ScanResult.objects.create(
            scan=scan,
            **result
        )
