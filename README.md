# 🏥 HMS — Hospital Management System

A single-file Python desktop application built with `customtkinter`. All 10 modules are pre-loaded with dummy data, making it ready for screenshots and demonstrations.

---

## Requirements

- Python 3.12+
- [uv](https://docs.astral.sh/uv/) package manager

---

## Setup & Run

```bash
# 1. Clone the repository
git clone https://github.com/YasiruNandasiri/HMS.git
cd HMS

# 2. Install dependencies
uv sync

# 3. Run the app
uv run hms_app.py
```

---

## Demo Credentials

| Username | Password | Role |
|---|---|---|
| `admin` | `admin123` | Admin |
| `dr.silva` | `doc123` | Doctor |
| `dr.perera` | `doc123` | Doctor |
| `receptionist` | `rec123` | Receptionist |
| `pharmacist` | `pharm123` | Pharmacist |
| `labtech` | `lab123` | Lab Technician |

---

## Modules

| # | Module | Description |
|---|---|---|
| 1 | User Authentication | Login screen with role-based access |
| 2 | Patient Registry | 15 pre-loaded patients, add/view records |
| 3 | Appointments | 20 appointments with status filtering |
| 4 | Doctors & Staff | 8 doctors with schedule and specialty |
| 5 | Wards & Rooms | 12 rooms with occupancy status |
| 6 | Pharmacy | Inventory (low-stock alerts) + prescriptions |
| 7 | Laboratory | Test orders and result tracking |
| 8 | Billing | Invoice generation, payment status |
| 9 | Reports & Analytics | Revenue, workload, occupancy summaries |
| 10 | Global Search | Search across all modules by keyword |

---

## Sample Scenarios

### Scenario 1 — Successful Admin Login
- **Input:** Username: `admin` / Password: `admin123`
- **Expected:** Logged in as "Admin User" (role: Admin). Main dashboard opens with sidebar showing all 10 modules and today's stats.

### Scenario 2 — Failed Login (Wrong Password)
- **Input:** Username: `admin` / Password: `wrongpass`
- **Expected:** Login fails. Error message _"Invalid username or password."_ appears below the password field. User remains on the login screen; no window opens.

### Scenario 3 — Doctor Login
- **Input:** Username: `dr.silva` / Password: `doc123`
- **Expected:** Logged in as "Dr. Kamal Silva" (role: Doctor). Main dashboard opens showing the same full interface. The title bar reflects the logged-in user's name and role.

---

## Tech Stack

- **Language:** Python 3.12
- **UI Framework:** [customtkinter](https://github.com/TomSchimansky/CustomTkinter) 5.2.2
- **Package Manager:** [uv](https://docs.astral.sh/uv/)
- **Database:** None — all data is in-memory (dummy data)
