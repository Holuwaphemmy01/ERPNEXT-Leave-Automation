# HR Leave & Attendance Automation System

## Setup Instructions

### 1. Organisation Structure
To create the initial Departments (Engineering, HR) and Designations (Developer, Manager), run the following command in your bench:

```bash
bench execute leave_automation.leave_automation.utils.setup_data.setup_organisation_structure
```

This script is located at `leave_automation/leave_automation/utils/setup_data.py`.
It checks for existing records to avoid duplicates.

## Development Environment (Docker)

If you do not have a local Bench installed, you can use Docker:

1.  **Start the environment**:
    ```bash
    docker compose up -d
    ```

2.  **Initialize Site (First Time Only)**:
    ```bash
    docker compose exec backend bench new-site dev.localhost --admin-password admin --db-root-password admin --install-app leave_automation
    ```

3.  **Run the Setup Script**:
    ```bash
    docker compose exec backend bench --site dev.localhost execute leave_automation.leave_automation.utils.setup_data.setup_organisation_structure
    ```
