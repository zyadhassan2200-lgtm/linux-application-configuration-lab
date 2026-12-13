# Linux Application Configuration Lab

A hands-on Linux System Administration lab focused on managing application configuration files, permissions, application configuration loading, and backup & recovery.

## Overview

This project simulates a real-world scenario where a System Administrator is responsible for preparing and managing the configuration file of an application running on a Linux Server.

The simulated application is called **Inventory System**, which manages products, tracks warehouse quantities, and handles sales and purchasing operations.

The goal is not just to execute Linux commands, but to understand the reasoning behind each administrative decision.

بمعنى إن الهدف من التجربة هو فهم المشكلة، وتحديد المطلوب، واختيار الحل المناسب، وتنفيذه، ثم التحقق من النتيجة.

## Lab Objectives

Throughout this lab, I worked on:

- Understanding application configuration requirements.
- Understanding Logging Levels and their importance.
- Inspecting the Linux Server environment.
- Choosing an appropriate configuration file location.
- Creating and managing application configuration files.
- Configuring file ownership and permissions.
- Applying the Principle of Least Privilege.
- Simulating application configuration loading using Python.
- Creating and verifying configuration backups.
- Understanding the basic recovery process.

## Environment

| Component | Details |
|---|---|
| Operating System | Linux |
| Application Scenario | Inventory System |
| Configuration Format | KEY=VALUE |
| Configuration Location | `/etc/inventory/app.conf` |
| Backup Location | `/var/backups/inventory/` |
| Programming Language | Python |
| Access Management | Linux Users, Groups & Permissions |

## Project Structure

```text
linux-application-configuration-lab/
│
├── README.md
│
├── configuration/
│   └── app.conf
│
├── application/
│   └── inventory_app.py
│
└── screenshots/
```

## 1. Application Configuration

Before creating the configuration file, I identified the basic settings required by the simulated application.

Example:

```ini
APP_NAME=Inventory-System
APP_ENV=Development
SERVER_IP=192.168.1.100
SERVER_PORT=8080
LOG_LEVEL=INFO
```

Each configuration value serves a specific purpose:

- `APP_NAME`: Application name.
- `APP_ENV`: Application runtime environment.
- `SERVER_IP`: Target service IP address.
- `SERVER_PORT`: Target service port.
- `LOG_LEVEL`: Logging verbosity level.

### Understanding Logging Levels

Logging Levels help classify application events according to their severity.

| Level | Purpose |
|---|---|
| DEBUG | Detailed internal information |
| INFO | Normal application events |
| WARNING | Potential issues |
| ERROR | Errors that cause operations to fail |
| CRITICAL | Serious problems affecting application operation |

In this lab, I selected `INFO` as the logging level.

## 2. Linux Server Inspection

Before making changes, I inspected the existing server environment.

Commands used:

```bash
hostnamectl
ip -br addr
sudo ss -lntup
```

The purpose was to understand the operating system, network configuration, and currently listening services and ports.

## 3. Configuration File Management

I selected `/etc` as the configuration directory because it is the standard location for system-wide configuration files.

The configuration file was placed at:

```text
/etc/inventory/app.conf
```

Commands used:

```bash
sudo mkdir -p /etc/inventory
sudo nano /etc/inventory/app.conf
```

## 4. Permissions & Ownership

I created a dedicated administrative group called `sysadmins`.

The intended access policy was:

| Category | Permissions |
|---|---|
| Root | Read & Write |
| sysadmins | Read Only |
| Others | No Access |

Commands used:

```bash
sudo groupadd sysadmins
sudo usermod -aG sysadmins <username>
```

Ownership:

```bash
sudo chown root:sysadmins /etc/inventory
sudo chown root:sysadmins /etc/inventory/app.conf
```

Permissions:

```bash
sudo chmod 750 /etc/inventory
sudo chmod 640 /etc/inventory/app.conf
```

This configuration demonstrates the **Principle of Least Privilege**.

وهو مبدأ أمني بيهدف إلى منح كل مستخدم أقل قدر من الصلاحيات اللازمة لأداء وظيفته.

## 5. Application Configuration Loading

Creating a configuration file does not automatically make an application read it.

The application must be implemented to locate, open, read, and use the configuration values.

To demonstrate this, I created a simple Python program that simulates part of an application's configuration loading process.

The program:

- Opens the configuration file.
- Reads the configuration values.
- Checks for required settings.
- Converts the server port into an integer.
- Configures the Python logging system.
- Uses the loaded values during startup.

The application is a simulation, not a complete Inventory System or a production Linux service.

## 6. Backup & Recovery

I created a dedicated backup directory:

```text
/var/backups/inventory/
```

Then configured its ownership and permissions:

```bash
sudo install -d -o root -g sysadmins -m 750 /var/backups/inventory
```

Created a timestamped backup:

```bash
BACKUP_FILE="/var/backups/inventory/app.conf-$(date +%F_%H-%M-%S)"
sudo cp -p /etc/inventory/app.conf "$BACKUP_FILE"
```

Verified the backup:

```bash
sudo cmp -s /etc/inventory/app.conf "$BACKUP_FILE" \
&& echo "Backup Verified" \
|| echo "Backup Verification Failed"
```

A successful backup operation should always be followed by verification.

**Important:** Storing a backup on the same disk does not protect against complete disk failure. Production environments require additional backups on separate storage.

## Key Takeaways

This lab helped me understand that Linux System Administration is not simply about memorizing commands or learning command syntax.

Every administrative action should be based on understanding the system requirements and the purpose behind the operation.

The methodology I followed throughout this lab was:

1. Understand the problem.
2. Identify the requirements.
3. Inspect the existing environment.
4. Choose the appropriate solution.
5. Implement the solution.
6. Verify the results.

**Learning by Doing — Understanding the Why Behind Every Command.**

---

## Disclaimer 

This project is an educational lab designed to simulate selected Linux System Administration tasks.

The Python program demonstrates configuration loading and basic logging behavior. It does not represent a complete production application.
