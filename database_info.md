# DroidShield MySQL Database Configuration

## Database Details
- **Database Name**: `droidshield_db`
- **Username**: `droidshield_user`
- **Password**: `droidshield_password`
- **Host**: `localhost`
- **Port**: `3306`
- **Engine**: MySQL 8.0

## Connection Information
```python
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.mysql',
        'NAME': 'droidshield_db',
        'USER': 'droidshield_user',
        'PASSWORD': 'droidshield_password',
        'HOST': 'localhost',
        'PORT': '3306',
        'OPTIONS': {
            'charset': 'utf8mb4',
            'init_command': "SET sql_mode='STRICT_TRANS_TABLES'",
        },
    }
}
```

## Admin Access
- **Username**: `admin`
- **Password**: `admin123`
- **Email**: `admin@droidshield.com`

## Database Tables
- `auth_group` - Django authentication groups
- `auth_group_permissions` - Group permissions
- `auth_permission` - User permissions
- `auth_user` - User accounts
- `auth_user_groups` - User group assignments
- `auth_user_user_permissions` - User permissions
- `core_apkfile` - Uploaded APK files
- `core_scan` - Security scan records
- `core_scanresult` - Scan results and vulnerabilities
- `core_toolinfo` - Security tool information
- `django_admin_log` - Admin action logs
- `django_content_type` - Content types
- `django_migrations` - Migration history
- `django_session` - User sessions

## MySQL Commands
```bash
# Connect to MySQL as root
sudo mysql

# Connect to the database
USE droidshield_db;

# Show all tables
SHOW TABLES;

# Show table structure
DESCRIBE core_apkfile;
DESCRIBE core_scan;
DESCRIBE core_scanresult;
```

## Backup and Restore
```bash
# Backup database
mysqldump -u droidshield_user -p droidshield_db > backup.sql

# Restore database
mysql -u droidshield_user -p droidshield_db < backup.sql
``` 