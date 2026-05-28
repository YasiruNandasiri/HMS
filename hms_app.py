"""
HMS - Hospital Management System
Single-file desktop application built with customtkinter.
All data is in-memory (dummy data pre-loaded).
Run: uv run hms_app.py
"""

import customtkinter as ctk
from tkinter import ttk, messagebox
import tkinter as tk
from datetime import datetime, timedelta
import random

# ─────────────────────────────────────────────────────────────────
# THEME
# ─────────────────────────────────────────────────────────────────
ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

SIDEBAR_BG   = "#1a1a2e"
CONTENT_BG   = "#16213e"
CARD_BG      = "#0f3460"
ACCENT       = "#4a9eff"
TEXT_PRIMARY = "#e2e8f0"
TEXT_MUTED   = "#94a3b8"
GREEN        = "#22c55e"
ORANGE       = "#f97316"
RED          = "#ef4444"
YELLOW       = "#eab308"
TREE_BG      = "#1e293b"
TREE_FG      = "#e2e8f0"
TREE_SEL     = "#1d4ed8"
TREE_HEADING = "#0f172a"

# ─────────────────────────────────────────────────────────────────
# DUMMY DATA
# ─────────────────────────────────────────────────────────────────
USERS = [
    {"id": "U001", "username": "admin",        "password": "admin123",  "role": "Admin",         "name": "Admin User",       "email": "admin@hms.lk"},
    {"id": "U002", "username": "dr.silva",     "password": "doc123",    "role": "Doctor",        "name": "Dr. Kamal Silva",  "email": "k.silva@hms.lk"},
    {"id": "U003", "username": "dr.perera",    "password": "doc123",    "role": "Doctor",        "name": "Dr. Amara Perera", "email": "a.perera@hms.lk"},
    {"id": "U004", "username": "receptionist", "password": "rec123",    "role": "Receptionist",  "name": "Nimal Fernando",   "email": "n.fernando@hms.lk"},
    {"id": "U005", "username": "pharmacist",   "password": "pharm123",  "role": "Pharmacist",    "name": "Sunethra Dias",    "email": "s.dias@hms.lk"},
    {"id": "U006", "username": "labtech",      "password": "lab123",    "role": "Lab Technician","name": "Roshan Bandara",   "email": "r.bandara@hms.lk"},
]

PATIENTS = [
    {"id": "P001", "name": "Tharindu Wickramasinghe", "age": 34, "gender": "Male",   "blood_group": "O+",  "contact": "077-1234567", "email": "tharindu@email.com",  "address": "12, Galle Rd, Colombo 03",    "registered": "2024-01-15", "emergency_contact": "077-7654321"},
    {"id": "P002", "name": "Sanduni Rajapaksha",       "age": 27, "gender": "Female", "blood_group": "A+",  "contact": "071-9876543", "email": "sanduni@email.com",    "address": "45, Kandy Rd, Peradeniya",    "registered": "2024-02-20", "emergency_contact": "071-3456789"},
    {"id": "P003", "name": "Mahinda Gunasekara",       "age": 55, "gender": "Male",   "blood_group": "B-",  "contact": "076-5554433", "email": "mahinda@email.com",    "address": "78, Main St, Galle",          "registered": "2024-03-10", "emergency_contact": "076-9876543"},
    {"id": "P004", "name": "Priyanka Senanayake",      "age": 42, "gender": "Female", "blood_group": "AB+", "contact": "070-1122334", "email": "priyanka@email.com",   "address": "23, Lake Rd, Kandy",          "registered": "2024-03-22", "emergency_contact": "070-4433221"},
    {"id": "P005", "name": "Kasun Mendis",             "age": 19, "gender": "Male",   "blood_group": "O-",  "contact": "078-9988776", "email": "kasun@email.com",      "address": "56, Temple Rd, Matara",       "registered": "2024-04-05", "emergency_contact": "078-6677889"},
    {"id": "P006", "name": "Dilrukshi Amarasinghe",    "age": 38, "gender": "Female", "blood_group": "A-",  "contact": "075-3344556", "email": "dilrukshi@email.com",  "address": "90, Beach Rd, Negombo",       "registered": "2024-04-18", "emergency_contact": "075-6655443"},
    {"id": "P007", "name": "Nuwan Rathnayake",         "age": 61, "gender": "Male",   "blood_group": "B+",  "contact": "072-7788990", "email": "nuwan@email.com",      "address": "14, Hill St, Nuwara Eliya",   "registered": "2024-05-02", "emergency_contact": "072-0099887"},
    {"id": "P008", "name": "Chamari Jayawardena",      "age": 30, "gender": "Female", "blood_group": "O+",  "contact": "077-4455667", "email": "chamari@email.com",    "address": "37, Church Rd, Jaffna",       "registered": "2024-05-14", "emergency_contact": "077-7664455"},
    {"id": "P009", "name": "Saman Kumara",             "age": 47, "gender": "Male",   "blood_group": "A+",  "contact": "071-2233445", "email": "saman@email.com",      "address": "62, Station Rd, Kurunegala",  "registered": "2024-06-01", "emergency_contact": "071-5544332"},
    {"id": "P010", "name": "Anusha Wickremaratne",     "age": 23, "gender": "Female", "blood_group": "AB-", "contact": "076-6677889", "email": "anusha@email.com",     "address": "88, Park Rd, Anuradhapura",   "registered": "2024-06-19", "emergency_contact": "076-9988776"},
    {"id": "P011", "name": "Gayan Dissanayake",        "age": 52, "gender": "Male",   "blood_group": "B+",  "contact": "070-5566778", "email": "gayan@email.com",      "address": "25, River Rd, Ratnapura",     "registered": "2024-07-07", "emergency_contact": "070-8877665"},
    {"id": "P012", "name": "Malini Samaraweera",       "age": 66, "gender": "Female", "blood_group": "O+",  "contact": "078-1122334", "email": "malini@email.com",     "address": "43, Queen St, Badulla",       "registered": "2024-07-23", "emergency_contact": "078-4433221"},
    {"id": "P013", "name": "Ruwan Herath",             "age": 29, "gender": "Male",   "blood_group": "A+",  "contact": "075-8899001", "email": "ruwan@email.com",      "address": "71, Sea View Rd, Trincomalee","registered": "2024-08-05", "emergency_contact": "075-1009988"},
    {"id": "P014", "name": "Nadeeka Pathirana",        "age": 35, "gender": "Female", "blood_group": "B-",  "contact": "072-4455667", "email": "nadeeka@email.com",    "address": "18, Garden Rd, Colombo 07",   "registered": "2024-08-20", "emergency_contact": "072-7664455"},
    {"id": "P015", "name": "Asanka Gunawardena",       "age": 44, "gender": "Male",   "blood_group": "O+",  "contact": "077-3344556", "email": "asanka@email.com",     "address": "55, Hospital Rd, Kalutara",   "registered": "2024-09-02", "emergency_contact": "077-6655443"},
]

DOCTORS = [
    {"id": "D001", "name": "Dr. Kamal Silva",      "specialty": "Cardiology",        "department": "Cardiology",     "contact": "011-2345678", "email": "k.silva@hms.lk",   "schedule": "Mon/Wed/Fri 8am-4pm",  "status": "Active"},
    {"id": "D002", "name": "Dr. Amara Perera",     "specialty": "Neurology",         "department": "Neurology",      "contact": "011-3456789", "email": "a.perera@hms.lk",  "schedule": "Tue/Thu 9am-5pm",      "status": "Active"},
    {"id": "D003", "name": "Dr. Sunil Fonseka",    "specialty": "Orthopedics",       "department": "Orthopedics",    "contact": "011-4567890", "email": "s.fonseka@hms.lk", "schedule": "Mon-Fri 8am-2pm",      "status": "Active"},
    {"id": "D004", "name": "Dr. Preethi Mendis",   "specialty": "Pediatrics",        "department": "Pediatrics",     "contact": "011-5678901", "email": "p.mendis@hms.lk",  "schedule": "Mon/Tue/Thu 10am-6pm", "status": "Active"},
    {"id": "D005", "name": "Dr. Rohan Fernando",   "specialty": "Dermatology",       "department": "Dermatology",    "contact": "011-6789012", "email": "r.fernando@hms.lk","schedule": "Wed/Fri 8am-3pm",      "status": "On Leave"},
    {"id": "D006", "name": "Dr. Nalini Wickrama",  "specialty": "Gynecology",        "department": "OB/GYN",         "contact": "011-7890123", "email": "n.wickrama@hms.lk","schedule": "Mon-Fri 9am-5pm",      "status": "Active"},
    {"id": "D007", "name": "Dr. Chaminda Rajapak", "specialty": "General Surgery",   "department": "Surgery",        "contact": "011-8901234", "email": "c.rajapak@hms.lk", "schedule": "Tue/Wed/Fri 7am-3pm",  "status": "Active"},
    {"id": "D008", "name": "Dr. Wasantha Bandara", "specialty": "Ophthalmology",     "department": "Ophthalmology",  "contact": "011-9012345", "email": "w.bandara@hms.lk", "schedule": "Mon/Thu 9am-1pm",      "status": "Active"},
]

APPOINTMENTS = [
    {"id": "A001", "patient": "Tharindu Wickramasinghe", "doctor": "Dr. Kamal Silva",      "date": "2026-05-28", "time": "09:00 AM", "type": "Consultation",     "status": "Scheduled",  "notes": "Follow-up on chest pain"},
    {"id": "A002", "patient": "Sanduni Rajapaksha",       "doctor": "Dr. Amara Perera",     "date": "2026-05-28", "time": "10:30 AM", "type": "Follow-up",        "status": "Completed",  "notes": "Migraine treatment review"},
    {"id": "A003", "patient": "Mahinda Gunasekara",       "doctor": "Dr. Sunil Fonseka",    "date": "2026-05-28", "time": "11:00 AM", "type": "Consultation",     "status": "Scheduled",  "notes": "Knee pain evaluation"},
    {"id": "A004", "patient": "Priyanka Senanayake",      "doctor": "Dr. Preethi Mendis",   "date": "2026-05-29", "time": "09:30 AM", "type": "Check-up",         "status": "Scheduled",  "notes": "Routine annual check-up"},
    {"id": "A005", "patient": "Kasun Mendis",             "doctor": "Dr. Nalini Wickrama",  "date": "2026-05-29", "time": "02:00 PM", "type": "Consultation",     "status": "Scheduled",  "notes": "Initial consultation"},
    {"id": "A006", "patient": "Dilrukshi Amarasinghe",    "doctor": "Dr. Rohan Fernando",   "date": "2026-05-27", "time": "10:00 AM", "type": "Follow-up",        "status": "Completed",  "notes": "Skin allergy treatment"},
    {"id": "A007", "patient": "Nuwan Rathnayake",         "doctor": "Dr. Kamal Silva",      "date": "2026-05-27", "time": "03:00 PM", "type": "Emergency",        "status": "Completed",  "notes": "Chest pain - emergency"},
    {"id": "A008", "patient": "Chamari Jayawardena",      "doctor": "Dr. Chaminda Rajapak", "date": "2026-05-26", "time": "08:30 AM", "type": "Surgery Consult",  "status": "Completed",  "notes": "Pre-op consultation"},
    {"id": "A009", "patient": "Saman Kumara",             "doctor": "Dr. Wasantha Bandara", "date": "2026-05-30", "time": "09:00 AM", "type": "Check-up",         "status": "Scheduled",  "notes": "Annual eye check-up"},
    {"id": "A010", "patient": "Anusha Wickremaratne",     "doctor": "Dr. Preethi Mendis",   "date": "2026-05-30", "time": "11:30 AM", "type": "Consultation",     "status": "Scheduled",  "notes": "Pediatric consultation"},
    {"id": "A011", "patient": "Gayan Dissanayake",        "doctor": "Dr. Sunil Fonseka",    "date": "2026-05-25", "time": "01:00 PM", "type": "Follow-up",        "status": "Completed",  "notes": "Post-surgery follow-up"},
    {"id": "A012", "patient": "Malini Samaraweera",       "doctor": "Dr. Amara Perera",     "date": "2026-05-28", "time": "02:30 PM", "type": "Consultation",     "status": "Cancelled",  "notes": "Patient rescheduled"},
    {"id": "A013", "patient": "Ruwan Herath",             "doctor": "Dr. Nalini Wickrama",  "date": "2026-05-31", "time": "10:00 AM", "type": "Follow-up",        "status": "Scheduled",  "notes": "Post-natal check"},
    {"id": "A014", "patient": "Nadeeka Pathirana",        "doctor": "Dr. Kamal Silva",      "date": "2026-05-31", "time": "03:30 PM", "type": "Check-up",         "status": "Scheduled",  "notes": "Blood pressure monitoring"},
    {"id": "A015", "patient": "Asanka Gunawardena",       "doctor": "Dr. Chaminda Rajapak", "date": "2026-05-26", "time": "07:30 AM", "type": "Surgery",          "status": "Completed",  "notes": "Appendectomy"},
    {"id": "A016", "patient": "Tharindu Wickramasinghe", "doctor": "Dr. Kamal Silva",      "date": "2026-05-20", "time": "09:00 AM", "type": "Consultation",     "status": "Completed",  "notes": "Initial heart consultation"},
    {"id": "A017", "patient": "Sanduni Rajapaksha",       "doctor": "Dr. Amara Perera",     "date": "2026-05-15", "time": "10:00 AM", "type": "Consultation",     "status": "Completed",  "notes": "Headache diagnosis"},
    {"id": "A018", "patient": "Kasun Mendis",             "doctor": "Dr. Rohan Fernando",   "date": "2026-05-10", "time": "11:00 AM", "type": "Consultation",     "status": "Cancelled",  "notes": "Patient no show"},
    {"id": "A019", "patient": "Priyanka Senanayake",      "doctor": "Dr. Sunil Fonseka",    "date": "2026-05-05", "time": "02:00 PM", "type": "Follow-up",        "status": "Completed",  "notes": "Shoulder injury rehab"},
    {"id": "A020", "patient": "Nuwan Rathnayake",         "doctor": "Dr. Wasantha Bandara", "date": "2026-05-01", "time": "09:30 AM", "type": "Check-up",         "status": "Completed",  "notes": "Glaucoma monitoring"},
]

ROOMS = [
    {"id": "R001", "room_no": "101", "ward": "General Ward",   "type": "Single",  "capacity": 1, "patient": "Nuwan Rathnayake",   "status": "Occupied"},
    {"id": "R002", "room_no": "102", "ward": "General Ward",   "type": "Single",  "capacity": 1, "patient": "",                   "status": "Available"},
    {"id": "R003", "room_no": "103", "ward": "General Ward",   "type": "Twin",    "capacity": 2, "patient": "Malini Samaraweera", "status": "Occupied"},
    {"id": "R004", "room_no": "104", "ward": "General Ward",   "type": "Twin",    "capacity": 2, "patient": "",                   "status": "Available"},
    {"id": "R005", "room_no": "201", "ward": "ICU",            "type": "ICU",     "capacity": 1, "patient": "Gayan Dissanayake",  "status": "Occupied"},
    {"id": "R006", "room_no": "202", "ward": "ICU",            "type": "ICU",     "capacity": 1, "patient": "",                   "status": "Available"},
    {"id": "R007", "room_no": "301", "ward": "Pediatric Ward", "type": "Single",  "capacity": 1, "patient": "Anusha Wickremaratne","status": "Occupied"},
    {"id": "R008", "room_no": "302", "ward": "Pediatric Ward", "type": "Twin",    "capacity": 2, "patient": "",                   "status": "Maintenance"},
    {"id": "R009", "room_no": "401", "ward": "Maternity Ward", "type": "Single",  "capacity": 1, "patient": "Sanduni Rajapaksha",  "status": "Occupied"},
    {"id": "R010", "room_no": "402", "ward": "Maternity Ward", "type": "Single",  "capacity": 1, "patient": "",                   "status": "Available"},
    {"id": "R011", "room_no": "501", "ward": "Surgical Ward",  "type": "Single",  "capacity": 1, "patient": "Asanka Gunawardena",  "status": "Occupied"},
    {"id": "R012", "room_no": "502", "ward": "Surgical Ward",  "type": "Twin",    "capacity": 2, "patient": "",                   "status": "Available"},
]

MEDICATIONS = [
    {"id": "M001", "name": "Paracetamol 500mg",     "category": "Analgesic",       "stock": 850, "unit": "Tablets",  "price": 2.50,  "supplier": "Astron Ltd",        "expiry": "2027-06-30", "reorder": 100},
    {"id": "M002", "name": "Amoxicillin 250mg",     "category": "Antibiotic",      "stock": 320, "unit": "Capsules", "price": 8.00,  "supplier": "CIC Holdings",      "expiry": "2027-03-15", "reorder": 50},
    {"id": "M003", "name": "Metformin 500mg",        "category": "Antidiabetic",    "stock": 600, "unit": "Tablets",  "price": 5.00,  "supplier": "Hemas Holdings",    "expiry": "2026-12-31", "reorder": 80},
    {"id": "M004", "name": "Atorvastatin 10mg",     "category": "Statin",          "stock": 45,  "unit": "Tablets",  "price": 15.00, "supplier": "Astron Ltd",        "expiry": "2027-09-20", "reorder": 60},
    {"id": "M005", "name": "Lisinopril 5mg",        "category": "ACE Inhibitor",   "stock": 210, "unit": "Tablets",  "price": 12.00, "supplier": "CIC Holdings",      "expiry": "2027-01-10", "reorder": 50},
    {"id": "M006", "name": "Omeprazole 20mg",       "category": "PPI",             "stock": 30,  "unit": "Capsules", "price": 18.00, "supplier": "Hemas Holdings",    "expiry": "2026-10-05", "reorder": 40},
    {"id": "M007", "name": "Salbutamol Inhaler",    "category": "Bronchodilator",  "stock": 75,  "unit": "Pcs",      "price": 250.00,"supplier": "Glaxo Lanka",       "expiry": "2027-04-30", "reorder": 20},
    {"id": "M008", "name": "Insulin (Regular)",     "category": "Antidiabetic",    "stock": 25,  "unit": "Vials",    "price": 400.00,"supplier": "Novo Nordisk Lanka","expiry": "2026-11-15", "reorder": 30},
    {"id": "M009", "name": "Warfarin 5mg",          "category": "Anticoagulant",   "stock": 180, "unit": "Tablets",  "price": 20.00, "supplier": "Astron Ltd",        "expiry": "2027-07-25", "reorder": 40},
    {"id": "M010", "name": "Cetirizine 10mg",       "category": "Antihistamine",   "stock": 500, "unit": "Tablets",  "price": 4.00,  "supplier": "CIC Holdings",      "expiry": "2027-02-28", "reorder": 60},
    {"id": "M011", "name": "Ibuprofen 400mg",       "category": "NSAID",           "stock": 15,  "unit": "Tablets",  "price": 6.00,  "supplier": "Hemas Holdings",    "expiry": "2027-05-12", "reorder": 80},
    {"id": "M012", "name": "Prednisolone 5mg",      "category": "Corticosteroid",  "stock": 240, "unit": "Tablets",  "price": 7.50,  "supplier": "Astron Ltd",        "expiry": "2027-08-18", "reorder": 40},
    {"id": "M013", "name": "Fluconazole 150mg",     "category": "Antifungal",      "stock": 90,  "unit": "Capsules", "price": 35.00, "supplier": "CIC Holdings",      "expiry": "2027-06-01", "reorder": 30},
    {"id": "M014", "name": "Normal Saline 500ml",   "category": "IV Fluid",        "stock": 60,  "unit": "Bags",     "price": 85.00, "supplier": "Hemas Holdings",    "expiry": "2026-09-30", "reorder": 20},
    {"id": "M015", "name": "Morphine 10mg/ml",      "category": "Opioid Analgesic","stock": 8,   "unit": "Ampoules", "price": 180.00,"supplier": "Glaxo Lanka",       "expiry": "2026-08-20", "reorder": 15},
]

LAB_TESTS = [
    {"id": "L001", "patient": "Tharindu Wickramasinghe", "test": "Full Blood Count",      "ordered_by": "Dr. Kamal Silva",      "date": "2026-05-28", "status": "Completed",  "result": "Normal – Hb 14.2 g/dL, WBC 7500/μL"},
    {"id": "L002", "patient": "Sanduni Rajapaksha",       "test": "MRI Brain",             "ordered_by": "Dr. Amara Perera",     "date": "2026-05-27", "status": "Completed",  "result": "No significant abnormality detected"},
    {"id": "L003", "patient": "Mahinda Gunasekara",       "test": "X-Ray Knee",            "ordered_by": "Dr. Sunil Fonseka",    "date": "2026-05-28", "status": "In Progress","result": ""},
    {"id": "L004", "patient": "Priyanka Senanayake",      "test": "Lipid Profile",         "ordered_by": "Dr. Kamal Silva",      "date": "2026-05-26", "status": "Completed",  "result": "LDL 145 mg/dL (Borderline High)"},
    {"id": "L005", "patient": "Kasun Mendis",             "test": "Urine Full Report",     "ordered_by": "Dr. Nalini Wickrama",  "date": "2026-05-29", "status": "Pending",    "result": ""},
    {"id": "L006", "patient": "Nuwan Rathnayake",         "test": "ECG",                   "ordered_by": "Dr. Kamal Silva",      "date": "2026-05-27", "status": "Completed",  "result": "Sinus rhythm, no ST changes"},
    {"id": "L007", "patient": "Gayan Dissanayake",        "test": "Blood Glucose (FBS)",   "ordered_by": "Dr. Amara Perera",     "date": "2026-05-28", "status": "In Progress","result": ""},
    {"id": "L008", "patient": "Chamari Jayawardena",      "test": "Ultrasound Abdomen",    "ordered_by": "Dr. Chaminda Rajapak", "date": "2026-05-25", "status": "Completed",  "result": "Normal liver, gallbladder, kidneys"},
    {"id": "L009", "patient": "Malini Samaraweera",       "test": "Thyroid Function Test", "ordered_by": "Dr. Preethi Mendis",   "date": "2026-05-30", "status": "Pending",    "result": ""},
    {"id": "L010", "patient": "Ruwan Herath",             "test": "Complete Metabolic Panel","ordered_by": "Dr. Nalini Wickrama","date": "2026-05-26", "status": "Completed",  "result": "All values within normal range"},
    {"id": "L011", "patient": "Asanka Gunawardena",       "test": "Wound Culture",         "ordered_by": "Dr. Chaminda Rajapak", "date": "2026-05-28", "status": "In Progress","result": ""},
    {"id": "L012", "patient": "Dilrukshi Amarasinghe",    "test": "Skin Biopsy",           "ordered_by": "Dr. Rohan Fernando",   "date": "2026-05-24", "status": "Completed",  "result": "Mild eczematous dermatitis, no malignancy"},
]

BILLS = [
    {"id": "B001", "patient": "Tharindu Wickramasinghe", "date": "2026-05-28", "consult_fee": 2500.00, "lab_fee": 1800.00, "med_fee": 500.00,  "total": 4800.00,  "paid": 4800.00,  "balance": 0.00,   "status": "Paid"},
    {"id": "B002", "patient": "Sanduni Rajapaksha",       "date": "2026-05-27", "consult_fee": 3000.00, "lab_fee": 8500.00, "med_fee": 800.00,  "total": 12300.00, "paid": 7000.00,  "balance": 5300.00,"status": "Partial"},
    {"id": "B003", "patient": "Nuwan Rathnayake",         "date": "2026-05-27", "consult_fee": 2500.00, "lab_fee": 1200.00, "med_fee": 300.00,  "total": 4000.00,  "paid": 4000.00,  "balance": 0.00,   "status": "Paid"},
    {"id": "B004", "patient": "Chamari Jayawardena",      "date": "2026-05-26", "consult_fee": 3500.00, "lab_fee": 2200.00, "med_fee": 1200.00, "total": 6900.00,  "paid": 0.00,     "balance": 6900.00,"status": "Unpaid"},
    {"id": "B005", "patient": "Asanka Gunawardena",       "date": "2026-05-26", "consult_fee": 5000.00, "lab_fee": 3500.00, "med_fee": 2200.00, "total": 10700.00, "paid": 5000.00,  "balance": 5700.00,"status": "Partial"},
    {"id": "B006", "patient": "Gayan Dissanayake",        "date": "2026-05-25", "consult_fee": 2500.00, "lab_fee": 900.00,  "med_fee": 600.00,  "total": 4000.00,  "paid": 4000.00,  "balance": 0.00,   "status": "Paid"},
    {"id": "B007", "patient": "Dilrukshi Amarasinghe",    "date": "2026-05-24", "consult_fee": 2000.00, "lab_fee": 4500.00, "med_fee": 350.00,  "total": 6850.00,  "paid": 6850.00,  "balance": 0.00,   "status": "Paid"},
    {"id": "B008", "patient": "Malini Samaraweera",       "date": "2026-05-23", "consult_fee": 2500.00, "lab_fee": 1500.00, "med_fee": 700.00,  "total": 4700.00,  "paid": 0.00,     "balance": 4700.00,"status": "Unpaid"},
    {"id": "B009", "patient": "Priyanka Senanayake",      "date": "2026-05-19", "consult_fee": 3000.00, "lab_fee": 1200.00, "med_fee": 500.00,  "total": 4700.00,  "paid": 4700.00,  "balance": 0.00,   "status": "Paid"},
    {"id": "B010", "patient": "Ruwan Herath",             "date": "2026-05-26", "consult_fee": 3500.00, "lab_fee": 2800.00, "med_fee": 900.00,  "total": 7200.00,  "paid": 3000.00,  "balance": 4200.00,"status": "Partial"},
]

PRESCRIPTIONS = [
    {"id": "PR001", "patient": "Tharindu Wickramasinghe", "doctor": "Dr. Kamal Silva",      "date": "2026-05-28", "medication": "Atorvastatin 10mg",  "dosage": "1 tablet daily",     "duration": "30 days", "status": "Dispensed"},
    {"id": "PR002", "patient": "Sanduni Rajapaksha",       "doctor": "Dr. Amara Perera",     "date": "2026-05-27", "medication": "Paracetamol 500mg",  "dosage": "2 tablets 3x daily", "duration": "7 days",  "status": "Dispensed"},
    {"id": "PR003", "patient": "Nuwan Rathnayake",         "doctor": "Dr. Kamal Silva",      "date": "2026-05-27", "medication": "Warfarin 5mg",       "dosage": "1 tablet daily",     "duration": "60 days", "status": "Dispensed"},
    {"id": "PR004", "patient": "Asanka Gunawardena",       "doctor": "Dr. Chaminda Rajapak", "date": "2026-05-26", "medication": "Amoxicillin 250mg",  "dosage": "1 capsule 3x daily", "duration": "10 days", "status": "Pending"},
    {"id": "PR005", "patient": "Gayan Dissanayake",        "doctor": "Dr. Amara Perera",     "date": "2026-05-25", "medication": "Metformin 500mg",    "dosage": "1 tablet 2x daily",  "duration": "90 days", "status": "Dispensed"},
    {"id": "PR006", "patient": "Priyanka Senanayake",      "doctor": "Dr. Sunil Fonseka",    "date": "2026-05-19", "medication": "Ibuprofen 400mg",    "dosage": "1 tablet 3x daily",  "duration": "5 days",  "status": "Dispensed"},
    {"id": "PR007", "patient": "Malini Samaraweera",       "doctor": "Dr. Preethi Mendis",   "date": "2026-05-23", "medication": "Lisinopril 5mg",     "dosage": "1 tablet daily",     "duration": "30 days", "status": "Pending"},
]

# Mutable session state
CURRENT_USER = {}

# ─────────────────────────────────────────────────────────────────
# HELPERS
# ─────────────────────────────────────────────────────────────────
def style_treeview(tree: ttk.Treeview):
    """Apply dark styling to a ttk.Treeview."""
    style = ttk.Style()
    style.theme_use("clam")
    style.configure("Dark.Treeview",
                    background=TREE_BG, foreground=TREE_FG,
                    fieldbackground=TREE_BG, rowheight=26,
                    borderwidth=0, relief="flat",
                    font=("Helvetica", 11))
    style.configure("Dark.Treeview.Heading",
                    background=TREE_HEADING, foreground=ACCENT,
                    font=("Helvetica", 11, "bold"), relief="flat",
                    borderwidth=0)
    style.map("Dark.Treeview",
              background=[("selected", TREE_SEL)],
              foreground=[("selected", TEXT_PRIMARY)])
    style.map("Dark.Treeview.Heading", background=[("active", TREE_HEADING)])
    tree.configure(style="Dark.Treeview")
    tree.tag_configure("even", background="#1e293b")
    tree.tag_configure("odd",  background="#172033")
    tree.tag_configure("green",  foreground=GREEN)
    tree.tag_configure("orange", foreground=ORANGE)
    tree.tag_configure("red",    foreground=RED)
    tree.tag_configure("blue",   foreground=ACCENT)
    tree.tag_configure("yellow", foreground=YELLOW)
    tree.tag_configure("lowstock", foreground=RED, background="#2a1a1a")


def make_treeview(parent, columns: list[tuple], height=14):
    """Create a styled Treeview with scrollbar inside `parent`."""
    frame = ctk.CTkFrame(parent, fg_color=TREE_BG, corner_radius=8)
    frame.pack(fill="both", expand=True, padx=0, pady=0)

    col_ids = [c[0] for c in columns]
    tree = ttk.Treeview(frame, columns=col_ids, show="headings", height=height)
    style_treeview(tree)

    for cid, label, width, anchor in columns:
        tree.heading(cid, text=label, anchor=anchor)
        tree.column(cid, width=width, minwidth=40, anchor=anchor)

    vsb = ttk.Scrollbar(frame, orient="vertical", command=tree.yview)
    tree.configure(yscrollcommand=vsb.set)

    tree.grid(row=0, column=0, sticky="nsew")
    vsb.grid(row=0, column=1, sticky="ns")
    frame.grid_rowconfigure(0, weight=1)
    frame.grid_columnconfigure(0, weight=1)

    # Style scrollbar
    s = ttk.Style()
    s.configure("Vertical.TScrollbar", background="#1e293b", troughcolor=TREE_BG,
                 arrowcolor=TEXT_MUTED, borderwidth=0)

    return tree, frame


def make_modal(title, width, height, parent=None):
    """Return a centered CTkToplevel modal window."""
    modal = ctk.CTkToplevel(parent)
    modal.title(title)
    modal.resizable(False, False)
    modal.grab_set()
    sw = modal.winfo_screenwidth()
    sh = modal.winfo_screenheight()
    x = (sw - width) // 2
    y = (sh - height) // 2
    modal.geometry(f"{width}x{height}+{x}+{y}")
    modal.configure(fg_color="#0f172a")
    return modal


def field_row(parent, label_text, row, col=0, width=300, placeholder=""):
    """Create a label + CTkEntry pair; returns the entry widget."""
    ctk.CTkLabel(parent, text=label_text, font=("Helvetica", 12),
                 text_color=TEXT_MUTED).grid(row=row, column=col*2,
                 padx=(16, 8), pady=6, sticky="w")
    entry = ctk.CTkEntry(parent, width=width, placeholder_text=placeholder,
                         fg_color="#1e293b", border_color="#334155",
                         text_color=TEXT_PRIMARY)
    entry.grid(row=row, column=col*2+1, padx=(0, 16), pady=6, sticky="w")
    return entry


def section_title(parent, text, pady=(16, 4)):
    ctk.CTkLabel(parent, text=text, font=("Helvetica", 18, "bold"),
                 text_color=TEXT_PRIMARY).pack(anchor="w", padx=20, pady=pady)


def stat_card(parent, title, value, subtitle="", color=ACCENT, col=0, row=0):
    card = ctk.CTkFrame(parent, fg_color=CARD_BG, corner_radius=12)
    card.grid(row=row, column=col, padx=10, pady=10, sticky="nsew")
    ctk.CTkLabel(card, text=title, font=("Helvetica", 12),
                 text_color=TEXT_MUTED).pack(pady=(16, 0), padx=16)
    ctk.CTkLabel(card, text=str(value), font=("Helvetica", 32, "bold"),
                 text_color=color).pack(pady=4)
    if subtitle:
        ctk.CTkLabel(card, text=subtitle, font=("Helvetica", 11),
                     text_color=TEXT_MUTED).pack(pady=(0, 16))
    return card


def load_tree(tree, rows, status_col=None, status_map=None):
    """Clear and reload a Treeview with row coloring."""
    for item in tree.get_children():
        tree.delete(item)
    for i, row in enumerate(rows):
        tag = "even" if i % 2 == 0 else "odd"
        if status_col is not None and status_map:
            val = row[status_col]
            tag = status_map.get(val, tag)
        tree.insert("", "end", values=row, tags=(tag,))


# ─────────────────────────────────────────────────────────────────
# LOGIN SCREEN
# ─────────────────────────────────────────────────────────────────
class LoginApp(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("HMS — Hospital Management System")
        self.resizable(False, False)
        w, h = 440, 560
        sw, sh = self.winfo_screenwidth(), self.winfo_screenheight()
        self.geometry(f"{w}x{h}+{(sw-w)//2}+{(sh-h)//2}")
        self.configure(fg_color="#0f172a")
        self._build()

    def _build(self):
        # Card
        card = ctk.CTkFrame(self, fg_color=CARD_BG, corner_radius=16)
        card.place(relx=0.5, rely=0.5, anchor="center", relwidth=0.85, relheight=0.88)

        # Logo
        ctk.CTkLabel(card, text="🏥", font=("Helvetica", 52)).pack(pady=(30, 4))
        ctk.CTkLabel(card, text="HMS", font=("Helvetica", 32, "bold"),
                     text_color=ACCENT).pack()
        ctk.CTkLabel(card, text="Hospital Management System",
                     font=("Helvetica", 13), text_color=TEXT_MUTED).pack(pady=(0, 24))

        form = ctk.CTkFrame(card, fg_color="transparent")
        form.pack(fill="x", padx=30)

        ctk.CTkLabel(form, text="Username", font=("Helvetica", 12),
                     text_color=TEXT_MUTED, anchor="w").pack(fill="x")
        self.username_var = ctk.StringVar()
        self.username_entry = ctk.CTkEntry(form, textvariable=self.username_var,
                                            placeholder_text="Enter username",
                                            height=42, fg_color="#1e293b",
                                            border_color="#334155",
                                            text_color=TEXT_PRIMARY,
                                            font=("Helvetica", 13))
        self.username_entry.pack(fill="x", pady=(4, 12))

        ctk.CTkLabel(form, text="Password", font=("Helvetica", 12),
                     text_color=TEXT_MUTED, anchor="w").pack(fill="x")
        self.password_var = ctk.StringVar()
        self.password_entry = ctk.CTkEntry(form, textvariable=self.password_var,
                                            placeholder_text="Enter password",
                                            show="●", height=42,
                                            fg_color="#1e293b",
                                            border_color="#334155",
                                            text_color=TEXT_PRIMARY,
                                            font=("Helvetica", 13))
        self.password_entry.pack(fill="x", pady=(4, 20))

        self.error_label = ctk.CTkLabel(form, text="", font=("Helvetica", 12),
                                         text_color=RED)
        self.error_label.pack()

        ctk.CTkButton(form, text="Login", height=44,
                       font=("Helvetica", 14, "bold"),
                       command=self._login).pack(fill="x", pady=(4, 0))

        # Demo hint
        hint = ctk.CTkFrame(card, fg_color="#1a2744", corner_radius=8)
        hint.pack(fill="x", padx=30, pady=(18, 20))
        ctk.CTkLabel(hint, text="Demo credentials  |  admin / admin123",
                     font=("Helvetica", 11), text_color=TEXT_MUTED).pack(pady=8)

        self.username_entry.bind("<Return>", lambda e: self._login())
        self.password_entry.bind("<Return>", lambda e: self._login())

    def _login(self):
        u = self.username_var.get().strip()
        p = self.password_var.get().strip()
        if not u or not p:
            self.error_label.configure(text="Please enter username and password.")
            return
        for user in USERS:
            if user["username"] == u and user["password"] == p:
                CURRENT_USER.update(user)
                self.destroy()
                app = HMSApp()
                app.mainloop()
                return
        self.error_label.configure(text="Invalid username or password.")


# ─────────────────────────────────────────────────────────────────
# MAIN APPLICATION WINDOW
# ─────────────────────────────────────────────────────────────────
class HMSApp(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title(f"HMS — Hospital Management System  |  {CURRENT_USER.get('role', '')} : {CURRENT_USER.get('name', '')}")
        w, h = 1280, 780
        sw, sh = self.winfo_screenwidth(), self.winfo_screenheight()
        self.geometry(f"{w}x{h}+{(sw-w)//2}+{(sh-h)//2}")
        self.configure(fg_color=CONTENT_BG)
        self._build()
        self.show_frame("Dashboard")

    def _build(self):
        # ── Sidebar ──────────────────────────────────────────────
        self.sidebar = ctk.CTkFrame(self, width=220, fg_color=SIDEBAR_BG,
                                     corner_radius=0)
        self.sidebar.pack(side="left", fill="y")
        self.sidebar.pack_propagate(False)

        # Logo area
        logo_frame = ctk.CTkFrame(self.sidebar, fg_color="transparent")
        logo_frame.pack(fill="x", padx=16, pady=(20, 8))
        ctk.CTkLabel(logo_frame, text="🏥 HMS", font=("Helvetica", 20, "bold"),
                     text_color=ACCENT).pack(anchor="w")
        ctk.CTkLabel(logo_frame, text="Hospital Management System",
                     font=("Helvetica", 9), text_color=TEXT_MUTED,
                     wraplength=180, justify="left").pack(anchor="w")

        ctk.CTkFrame(self.sidebar, height=1, fg_color="#2d3748").pack(
            fill="x", padx=12, pady=8)

        # Nav buttons
        self.nav_buttons = {}
        NAV_ITEMS = [
            ("Dashboard",        "dashboard",  "🏠  Dashboard"),
            ("Patients",         "patients",   "👥  Patients"),
            ("Appointments",     "appts",      "📅  Appointments"),
            ("Doctors & Staff",  "doctors",    "👨‍⚕️  Doctors & Staff"),
            ("Wards & Rooms",    "wards",      "🛏  Wards & Rooms"),
            ("Pharmacy",         "pharmacy",   "💊  Pharmacy"),
            ("Laboratory",       "lab",        "🔬  Laboratory"),
            ("Billing",          "billing",    "💰  Billing"),
            ("Reports",          "reports",    "📊  Reports"),
            ("Search",           "search",     "🔍  Search"),
        ]
        nav_frame = ctk.CTkFrame(self.sidebar, fg_color="transparent")
        nav_frame.pack(fill="x", padx=8)

        for label, key, icon_label in NAV_ITEMS:
            btn = ctk.CTkButton(
                nav_frame, text=icon_label, anchor="w",
                height=40, corner_radius=8,
                fg_color="transparent", hover_color="#2d3a5e",
                text_color=TEXT_MUTED, font=("Helvetica", 13),
                command=lambda lbl=label: self.show_frame(lbl)
            )
            btn.pack(fill="x", pady=2)
            self.nav_buttons[label] = btn

        # User info at bottom
        self.sidebar.pack_propagate(False)
        bottom = ctk.CTkFrame(self.sidebar, fg_color="transparent")
        bottom.pack(side="bottom", fill="x", padx=12, pady=16)
        ctk.CTkFrame(bottom, height=1, fg_color="#2d3748").pack(fill="x", pady=(0, 10))
        ctk.CTkLabel(bottom, text=CURRENT_USER.get("name", ""),
                     font=("Helvetica", 12, "bold"),
                     text_color=TEXT_PRIMARY).pack(anchor="w")
        ctk.CTkLabel(bottom, text=CURRENT_USER.get("role", ""),
                     font=("Helvetica", 11), text_color=TEXT_MUTED).pack(anchor="w")
        ctk.CTkButton(bottom, text="⏏  Logout", height=34,
                       fg_color="#2d1b1b", hover_color="#4a1a1a",
                       text_color=RED, font=("Helvetica", 12),
                       command=self._logout).pack(fill="x", pady=(10, 0))

        # ── Content area ─────────────────────────────────────────
        self.content = ctk.CTkFrame(self, fg_color=CONTENT_BG, corner_radius=0)
        self.content.pack(side="right", fill="both", expand=True)

        # Instantiate all module frames
        self.frames = {
            "Dashboard":       DashboardFrame(self.content, self),
            "Patients":        PatientFrame(self.content, self),
            "Appointments":    AppointmentFrame(self.content, self),
            "Doctors & Staff": DoctorFrame(self.content, self),
            "Wards & Rooms":   WardFrame(self.content, self),
            "Pharmacy":        PharmacyFrame(self.content, self),
            "Laboratory":      LabFrame(self.content, self),
            "Billing":         BillingFrame(self.content, self),
            "Reports":         ReportsFrame(self.content, self),
            "Search":          SearchFrame(self.content, self),
        }
        for f in self.frames.values():
            f.place(relx=0, rely=0, relwidth=1, relheight=1)

    def show_frame(self, name):
        self.frames[name].lift()
        self.frames[name].refresh()
        # Update nav highlight
        for lbl, btn in self.nav_buttons.items():
            if lbl == name:
                btn.configure(fg_color="#1d4ed8", text_color=TEXT_PRIMARY)
            else:
                btn.configure(fg_color="transparent", text_color=TEXT_MUTED)

    def _logout(self):
        CURRENT_USER.clear()
        self.destroy()
        login = LoginApp()
        login.mainloop()


# ─────────────────────────────────────────────────────────────────
# BASE FRAME
# ─────────────────────────────────────────────────────────────────
class BaseFrame(ctk.CTkFrame):
    def __init__(self, parent, app):
        super().__init__(parent, fg_color=CONTENT_BG, corner_radius=0)
        self.app = app

    def refresh(self):
        pass


# ─────────────────────────────────────────────────────────────────
# 1. DASHBOARD
# ─────────────────────────────────────────────────────────────────
class DashboardFrame(BaseFrame):
    def __init__(self, parent, app):
        super().__init__(parent, app)
        self._build()

    def _build(self):
        # Header
        header = ctk.CTkFrame(self, fg_color="transparent")
        header.pack(fill="x", padx=24, pady=(20, 4))
        today = datetime.now().strftime("%A, %d %B %Y")
        ctk.CTkLabel(header, text=f"Welcome back, {CURRENT_USER.get('name', 'User')} 👋",
                     font=("Helvetica", 22, "bold"), text_color=TEXT_PRIMARY).pack(anchor="w")
        ctk.CTkLabel(header, text=today, font=("Helvetica", 13),
                     text_color=TEXT_MUTED).pack(anchor="w")

        # Stats grid
        stats_outer = ctk.CTkFrame(self, fg_color="transparent")
        stats_outer.pack(fill="x", padx=24, pady=12)
        for i in range(3):
            stats_outer.columnconfigure(i, weight=1)
        stats_outer.rowconfigure(0, weight=1)
        stats_outer.rowconfigure(1, weight=1)

        today_str = datetime.now().strftime("%Y-%m-%d")
        today_appts = sum(1 for a in APPOINTMENTS if a["date"] == today_str)
        avail_rooms = sum(1 for r in ROOMS if r["status"] == "Available")
        low_stock = sum(1 for m in MEDICATIONS if m["stock"] <= m["reorder"])
        unpaid_bills = sum(1 for b in BILLS if b["status"] in ("Unpaid", "Partial"))

        data = [
            ("Total Patients",      len(PATIENTS),       "Registered",         ACCENT,  0, 0),
            ("Today's Appointments",today_appts,         "Scheduled today",    GREEN,   0, 1),
            ("Active Doctors",      sum(1 for d in DOCTORS if d["status"]=="Active"), "On duty", "#a78bfa", 0, 2),
            ("Available Rooms",     avail_rooms,         f"of {len(ROOMS)} total", YELLOW, 1, 0),
            ("Pending Bills",       unpaid_bills,        "Require attention",  ORANGE,  1, 1),
            ("Low Stock Items",     low_stock,           "Below reorder level",RED,     1, 2),
        ]
        for title, value, sub, color, row, col in data:
            stat_card(stats_outer, title, value, sub, color, col, row)

        # Recent appointments
        ctk.CTkFrame(self, height=1, fg_color="#2d3748").pack(fill="x", padx=24, pady=(4, 0))
        ctk.CTkLabel(self, text="Recent Appointments",
                     font=("Helvetica", 15, "bold"), text_color=TEXT_PRIMARY).pack(
                         anchor="w", padx=24, pady=(10, 4))

        cols = [("id","ID",60,"center"),("patient","Patient",220,"w"),
                ("doctor","Doctor",200,"w"),("date","Date",110,"center"),
                ("time","Time",90,"center"),("type","Type",130,"center"),
                ("status","Status",100,"center")]
        self.recent_tree, _ = make_treeview(
            ctk.CTkFrame(self, fg_color="transparent"), cols, height=7)
        # get parent frame and pack it
        self.recent_tree.master.master.pack(fill="both", expand=True, padx=24, pady=(0, 16))

    def refresh(self):
        STATUS_MAP = {"Scheduled":"blue","Completed":"green",
                      "Cancelled":"red","In Progress":"orange"}
        recent = sorted(APPOINTMENTS, key=lambda a: a["date"], reverse=True)[:8]
        rows = [(a["id"],a["patient"],a["doctor"],a["date"],
                 a["time"],a["type"],a["status"]) for a in recent]
        load_tree(self.recent_tree, rows, status_col=6, status_map=STATUS_MAP)


# ─────────────────────────────────────────────────────────────────
# 2. PATIENTS
# ─────────────────────────────────────────────────────────────────
class PatientFrame(BaseFrame):
    def __init__(self, parent, app):
        super().__init__(parent, app)
        self._build()

    def _build(self):
        # Toolbar
        toolbar = ctk.CTkFrame(self, fg_color="transparent")
        toolbar.pack(fill="x", padx=24, pady=(18, 8))
        section_title(toolbar, "Patient Registry", pady=(0, 0))
        ctk.CTkButton(toolbar, text="+ Add Patient", width=140, height=36,
                       font=("Helvetica", 13), command=self._add_patient
                       ).pack(side="right")
        ctk.CTkLabel(toolbar, text=f"{len(PATIENTS)} patients registered",
                     font=("Helvetica", 12), text_color=TEXT_MUTED).pack(side="right", padx=16)

        # Table
        cols = [
            ("id",         "ID",             70,  "center"),
            ("name",       "Full Name",      220,  "w"),
            ("age",        "Age",            50,  "center"),
            ("gender",     "Gender",         80,  "center"),
            ("blood",      "Blood Grp",      80,  "center"),
            ("contact",    "Contact",        120,  "center"),
            ("email",      "Email",          200,  "w"),
            ("registered", "Registered",     110,  "center"),
        ]
        wrap = ctk.CTkFrame(self, fg_color="transparent")
        wrap.pack(fill="both", expand=True, padx=24, pady=(0, 16))
        self.tree, _ = make_treeview(wrap, cols, height=20)
        self.tree.bind("<Double-1>", self._view_patient)

    def refresh(self):
        rows = [(p["id"], p["name"], p["age"], p["gender"],
                 p["blood_group"], p["contact"], p["email"], p["registered"])
                for p in PATIENTS]
        load_tree(self.tree, rows)

    def _view_patient(self, event):
        sel = self.tree.focus()
        if not sel:
            return
        pid = self.tree.item(sel)["values"][0]
        patient = next((p for p in PATIENTS if p["id"] == pid), None)
        if not patient:
            return
        modal = make_modal("Patient Details", 540, 520)
        ctk.CTkLabel(modal, text=f"Patient Details — {patient['id']}",
                     font=("Helvetica", 16, "bold"), text_color=ACCENT).pack(pady=(20, 12))
        form = ctk.CTkFrame(modal, fg_color="#1e293b", corner_radius=10)
        form.pack(fill="both", expand=True, padx=20, pady=(0, 20))
        fields = [
            ("Full Name",          patient["name"]),
            ("Age",                patient["age"]),
            ("Gender",             patient["gender"]),
            ("Blood Group",        patient["blood_group"]),
            ("Contact",            patient["contact"]),
            ("Email",              patient["email"]),
            ("Address",            patient["address"]),
            ("Registered Date",    patient["registered"]),
            ("Emergency Contact",  patient["emergency_contact"]),
        ]
        for i, (lbl, val) in enumerate(fields):
            ctk.CTkLabel(form, text=lbl + ":", font=("Helvetica", 12),
                         text_color=TEXT_MUTED).grid(row=i, column=0, padx=16, pady=5, sticky="w")
            ctk.CTkLabel(form, text=str(val), font=("Helvetica", 12),
                         text_color=TEXT_PRIMARY).grid(row=i, column=1, padx=8, pady=5, sticky="w")
        ctk.CTkButton(modal, text="Close", command=modal.destroy,
                       fg_color="#1d4ed8").pack(pady=(0, 16))

    def _add_patient(self):
        modal = make_modal("Add New Patient", 560, 580)
        ctk.CTkLabel(modal, text="Add New Patient", font=("Helvetica", 16, "bold"),
                     text_color=ACCENT).pack(pady=(20, 8))
        form = ctk.CTkFrame(modal, fg_color="#1e293b", corner_radius=10)
        form.pack(fill="both", expand=True, padx=20, pady=(0, 10))
        entries = {}
        field_defs = [
            ("Full Name",  "name",              0, "e.g. John Smith"),
            ("Age",        "age",               1, "e.g. 34"),
            ("Gender",     "gender",            2, "Male / Female"),
            ("Blood Group","blood_group",        3, "e.g. O+"),
            ("Contact",    "contact",           4, "e.g. 077-1234567"),
            ("Email",      "email",             5, "e.g. john@email.com"),
            ("Address",    "address",           6, "Street, City"),
            ("Emerg. Contact","emergency_contact",7,"e.g. 077-7654321"),
        ]
        for label, key, row, ph in field_defs:
            ctk.CTkLabel(form, text=label + ":", font=("Helvetica", 12),
                         text_color=TEXT_MUTED).grid(row=row, column=0, padx=14, pady=6, sticky="w")
            e = ctk.CTkEntry(form, width=300, placeholder_text=ph,
                              fg_color="#0f172a", border_color="#334155",
                              text_color=TEXT_PRIMARY)
            e.grid(row=row, column=1, padx=(0, 14), pady=6, sticky="w")
            entries[key] = e

        def save():
            new_id = f"P{len(PATIENTS)+1:03d}"
            record = {k: (entries[k].get().strip() if k != "age" else entries[k].get().strip()) for k in entries}
            record["id"] = new_id
            record["registered"] = datetime.now().strftime("%Y-%m-%d")
            if not record["name"]:
                messagebox.showwarning("Missing Data", "Full Name is required.", parent=modal)
                return
            PATIENTS.append(record)
            self.refresh()
            modal.destroy()
            messagebox.showinfo("Success", f"Patient {new_id} added successfully.")

        ctk.CTkButton(modal, text="Save Patient", command=save,
                       fg_color="#1d4ed8", height=40,
                       font=("Helvetica", 13, "bold")).pack(pady=10)


# ─────────────────────────────────────────────────────────────────
# 3. APPOINTMENTS
# ─────────────────────────────────────────────────────────────────
class AppointmentFrame(BaseFrame):
    def __init__(self, parent, app):
        super().__init__(parent, app)
        self.filter_var = ctk.StringVar(value="All")
        self._build()

    def _build(self):
        toolbar = ctk.CTkFrame(self, fg_color="transparent")
        toolbar.pack(fill="x", padx=24, pady=(18, 8))
        section_title(toolbar, "Appointments", pady=(0, 0))
        ctk.CTkButton(toolbar, text="+ New Appointment", width=160, height=36,
                       font=("Helvetica", 13),
                       command=self._add_appt).pack(side="right")
        status_options = ["All", "Scheduled", "Completed", "Cancelled"]
        ctk.CTkOptionMenu(toolbar, values=status_options,
                           variable=self.filter_var,
                           width=140, height=36,
                           command=lambda _: self.refresh()).pack(side="right", padx=8)
        ctk.CTkLabel(toolbar, text="Filter:", font=("Helvetica", 12),
                     text_color=TEXT_MUTED).pack(side="right")

        cols = [
            ("id",      "ID",          70,  "center"),
            ("patient", "Patient",     200,  "w"),
            ("doctor",  "Doctor",      190,  "w"),
            ("date",    "Date",        110,  "center"),
            ("time",    "Time",         90,  "center"),
            ("type",    "Type",        130,  "center"),
            ("status",  "Status",      110,  "center"),
            ("notes",   "Notes",       220,  "w"),
        ]
        wrap = ctk.CTkFrame(self, fg_color="transparent")
        wrap.pack(fill="both", expand=True, padx=24, pady=(0, 16))
        self.tree, _ = make_treeview(wrap, cols, height=22)

    def refresh(self):
        f = self.filter_var.get()
        data = APPOINTMENTS if f == "All" else [a for a in APPOINTMENTS if a["status"] == f]
        data = sorted(data, key=lambda a: a["date"], reverse=True)
        STATUS_MAP = {"Scheduled": "blue", "Completed": "green", "Cancelled": "red"}
        rows = [(a["id"], a["patient"], a["doctor"], a["date"],
                 a["time"], a["type"], a["status"], a["notes"]) for a in data]
        load_tree(self.tree, rows, status_col=6, status_map=STATUS_MAP)

    def _add_appt(self):
        modal = make_modal("New Appointment", 500, 480)
        ctk.CTkLabel(modal, text="Schedule New Appointment",
                     font=("Helvetica", 16, "bold"), text_color=ACCENT).pack(pady=(18, 8))
        form = ctk.CTkFrame(modal, fg_color="#1e293b", corner_radius=10)
        form.pack(fill="both", expand=True, padx=20, pady=(0, 10))

        def mk_row(label, row, options=None, default=""):
            ctk.CTkLabel(form, text=label + ":", font=("Helvetica", 12),
                         text_color=TEXT_MUTED).grid(row=row, column=0, padx=14, pady=7, sticky="w")
            if options:
                var = ctk.StringVar(value=default or options[0])
                w = ctk.CTkOptionMenu(form, values=options, variable=var, width=280)
                w.grid(row=row, column=1, padx=(0, 14), pady=7, sticky="w")
                return var
            else:
                e = ctk.CTkEntry(form, width=280, placeholder_text=default,
                                  fg_color="#0f172a", border_color="#334155",
                                  text_color=TEXT_PRIMARY)
                e.grid(row=row, column=1, padx=(0, 14), pady=7, sticky="w")
                return e

        patient_names = [p["name"] for p in PATIENTS]
        doctor_names  = [d["name"] for d in DOCTORS]
        types = ["Consultation", "Follow-up", "Check-up", "Emergency", "Surgery Consult", "Surgery"]

        p_var = mk_row("Patient",  0, patient_names)
        d_var = mk_row("Doctor",   1, doctor_names)
        date_e = mk_row("Date",    2, default="YYYY-MM-DD")
        time_e = mk_row("Time",    3, default="HH:MM AM/PM")
        t_var  = mk_row("Type",    4, types)
        notes_e = mk_row("Notes",  5, default="Optional notes")

        def save():
            new_id = f"A{len(APPOINTMENTS)+1:03d}"
            APPOINTMENTS.append({
                "id": new_id,
                "patient": p_var.get(),
                "doctor":  d_var.get(),
                "date":    date_e.get().strip() or datetime.now().strftime("%Y-%m-%d"),
                "time":    time_e.get().strip() or "09:00 AM",
                "type":    t_var.get(),
                "status":  "Scheduled",
                "notes":   notes_e.get().strip(),
            })
            self.refresh()
            modal.destroy()

        ctk.CTkButton(modal, text="Schedule Appointment", command=save,
                       fg_color="#1d4ed8", height=40,
                       font=("Helvetica", 13, "bold")).pack(pady=10)


# ─────────────────────────────────────────────────────────────────
# 4. DOCTORS & STAFF
# ─────────────────────────────────────────────────────────────────
class DoctorFrame(BaseFrame):
    def __init__(self, parent, app):
        super().__init__(parent, app)
        self._build()

    def _build(self):
        toolbar = ctk.CTkFrame(self, fg_color="transparent")
        toolbar.pack(fill="x", padx=24, pady=(18, 8))
        section_title(toolbar, "Doctors & Staff", pady=(0, 0))
        ctk.CTkButton(toolbar, text="+ Add Staff", width=130, height=36,
                       font=("Helvetica", 13),
                       command=self._add_doctor).pack(side="right")

        cols = [
            ("id",        "ID",          70,  "center"),
            ("name",      "Name",        200,  "w"),
            ("specialty", "Specialty",   150,  "w"),
            ("dept",      "Department",  140,  "w"),
            ("contact",   "Contact",     120,  "center"),
            ("email",     "Email",       200,  "w"),
            ("schedule",  "Schedule",    190,  "w"),
            ("status",    "Status",       90,  "center"),
        ]
        wrap = ctk.CTkFrame(self, fg_color="transparent")
        wrap.pack(fill="both", expand=True, padx=24, pady=(0, 16))
        self.tree, _ = make_treeview(wrap, cols, height=18)
        self.tree.bind("<Double-1>", self._view_doctor)

    def refresh(self):
        STATUS_MAP = {"Active": "green", "On Leave": "orange", "Inactive": "red"}
        rows = [(d["id"], d["name"], d["specialty"], d["department"],
                 d["contact"], d["email"], d["schedule"], d["status"])
                for d in DOCTORS]
        load_tree(self.tree, rows, status_col=7, status_map=STATUS_MAP)

    def _view_doctor(self, event):
        sel = self.tree.focus()
        if not sel:
            return
        did = self.tree.item(sel)["values"][0]
        doc = next((d for d in DOCTORS if d["id"] == did), None)
        if not doc:
            return
        modal = make_modal("Doctor Details", 500, 400)
        ctk.CTkLabel(modal, text=doc["name"], font=("Helvetica", 16, "bold"),
                     text_color=ACCENT).pack(pady=(20, 12))
        form = ctk.CTkFrame(modal, fg_color="#1e293b", corner_radius=10)
        form.pack(fill="both", expand=True, padx=20, pady=(0, 20))
        for i, (lbl, val) in enumerate([
            ("ID", doc["id"]), ("Specialty", doc["specialty"]),
            ("Department", doc["department"]), ("Contact", doc["contact"]),
            ("Email", doc["email"]), ("Schedule", doc["schedule"]),
            ("Status", doc["status"]),
        ]):
            ctk.CTkLabel(form, text=lbl+":", font=("Helvetica",12),
                         text_color=TEXT_MUTED).grid(row=i,column=0,padx=16,pady=5,sticky="w")
            ctk.CTkLabel(form, text=str(val), font=("Helvetica",12),
                         text_color=TEXT_PRIMARY).grid(row=i,column=1,padx=8,pady=5,sticky="w")
        ctk.CTkButton(modal, text="Close", command=modal.destroy,
                       fg_color="#1d4ed8").pack(pady=(0,16))

    def _add_doctor(self):
        modal = make_modal("Add Staff Member", 520, 500)
        ctk.CTkLabel(modal, text="Add New Doctor / Staff",
                     font=("Helvetica", 16, "bold"), text_color=ACCENT).pack(pady=(18, 8))
        form = ctk.CTkFrame(modal, fg_color="#1e293b", corner_radius=10)
        form.pack(fill="both", expand=True, padx=20, pady=(0, 10))
        entries = {}
        for row, (lbl, key, ph) in enumerate([
            ("Full Name",  "name",       "Dr. First Last"),
            ("Specialty",  "specialty",  "e.g. Cardiology"),
            ("Department", "department", "e.g. Cardiology"),
            ("Contact",    "contact",    "011-XXXXXXX"),
            ("Email",      "email",      "name@hms.lk"),
            ("Schedule",   "schedule",   "e.g. Mon/Wed 8am-4pm"),
        ]):
            ctk.CTkLabel(form, text=lbl+":", font=("Helvetica",12),
                         text_color=TEXT_MUTED).grid(row=row,column=0,padx=14,pady=6,sticky="w")
            e = ctk.CTkEntry(form, width=290, placeholder_text=ph,
                              fg_color="#0f172a", border_color="#334155",
                              text_color=TEXT_PRIMARY)
            e.grid(row=row,column=1,padx=(0,14),pady=6,sticky="w")
            entries[key] = e

        ctk.CTkLabel(form, text="Status:", font=("Helvetica",12),
                     text_color=TEXT_MUTED).grid(row=6,column=0,padx=14,pady=6,sticky="w")
        status_var = ctk.StringVar(value="Active")
        ctk.CTkOptionMenu(form, values=["Active","On Leave","Inactive"],
                           variable=status_var, width=290
                           ).grid(row=6,column=1,padx=(0,14),pady=6,sticky="w")

        def save():
            new_id = f"D{len(DOCTORS)+1:03d}"
            record = {k: entries[k].get().strip() for k in entries}
            record["id"] = new_id
            record["status"] = status_var.get()
            if not record["name"]:
                messagebox.showwarning("Missing Data","Name is required.",parent=modal)
                return
            DOCTORS.append(record)
            self.refresh()
            modal.destroy()

        ctk.CTkButton(modal, text="Save", command=save,
                       fg_color="#1d4ed8", height=40,
                       font=("Helvetica",13,"bold")).pack(pady=10)


# ─────────────────────────────────────────────────────────────────
# 5. WARDS & ROOMS
# ─────────────────────────────────────────────────────────────────
class WardFrame(BaseFrame):
    def __init__(self, parent, app):
        super().__init__(parent, app)
        self.filter_var = ctk.StringVar(value="All")
        self._build()

    def _build(self):
        toolbar = ctk.CTkFrame(self, fg_color="transparent")
        toolbar.pack(fill="x", padx=24, pady=(18, 8))
        section_title(toolbar, "Ward & Room Management", pady=(0, 0))

        # Stats row
        stats = ctk.CTkFrame(self, fg_color="transparent")
        stats.pack(fill="x", padx=24, pady=(0, 8))
        for i in range(4):
            stats.columnconfigure(i, weight=1)
        occupied = sum(1 for r in ROOMS if r["status"] == "Occupied")
        available = sum(1 for r in ROOMS if r["status"] == "Available")
        maintenance = sum(1 for r in ROOMS if r["status"] == "Maintenance")
        stat_card(stats, "Total Rooms",  len(ROOMS), "",        ACCENT,  0, 0)
        stat_card(stats, "Occupied",     occupied,   "rooms",   ORANGE,  1, 0)
        stat_card(stats, "Available",    available,  "rooms",   GREEN,   2, 0)
        stat_card(stats, "Maintenance",  maintenance,"rooms",   RED,     3, 0)

        # Filter + table
        filter_row = ctk.CTkFrame(self, fg_color="transparent")
        filter_row.pack(fill="x", padx=24, pady=(4, 4))
        ctk.CTkLabel(filter_row, text="Filter by status:", font=("Helvetica",12),
                     text_color=TEXT_MUTED).pack(side="left")
        ctk.CTkOptionMenu(filter_row, values=["All","Occupied","Available","Maintenance"],
                           variable=self.filter_var, width=140, height=32,
                           command=lambda _: self.refresh()).pack(side="left", padx=8)

        cols = [
            ("id",       "ID",               70, "center"),
            ("room_no",  "Room No.",          90, "center"),
            ("ward",     "Ward",             160, "w"),
            ("type",     "Type",             100, "center"),
            ("capacity", "Capacity",          80, "center"),
            ("patient",  "Patient Assigned", 220, "w"),
            ("status",   "Status",           110, "center"),
        ]
        wrap = ctk.CTkFrame(self, fg_color="transparent")
        wrap.pack(fill="both", expand=True, padx=24, pady=(0, 16))
        self.tree, _ = make_treeview(wrap, cols, height=14)

    def refresh(self):
        f = self.filter_var.get()
        data = ROOMS if f == "All" else [r for r in ROOMS if r["status"] == f]
        STATUS_MAP = {"Occupied":"orange","Available":"green","Maintenance":"red"}
        rows = [(r["id"],r["room_no"],r["ward"],r["type"],
                 r["capacity"],r["patient"],r["status"]) for r in data]
        load_tree(self.tree, rows, status_col=6, status_map=STATUS_MAP)


# ─────────────────────────────────────────────────────────────────
# 6. PHARMACY
# ─────────────────────────────────────────────────────────────────
class PharmacyFrame(BaseFrame):
    def __init__(self, parent, app):
        super().__init__(parent, app)
        self._build()

    def _build(self):
        toolbar = ctk.CTkFrame(self, fg_color="transparent")
        toolbar.pack(fill="x", padx=24, pady=(18, 8))
        section_title(toolbar, "Pharmacy & Medication Management", pady=(0, 0))
        ctk.CTkButton(toolbar, text="+ Add Medication", width=160, height=36,
                       font=("Helvetica", 13),
                       command=self._add_med).pack(side="right")

        # Low stock warning
        low = sum(1 for m in MEDICATIONS if m["stock"] <= m["reorder"])
        if low:
            warn = ctk.CTkFrame(self, fg_color="#2a1a1a", corner_radius=8)
            warn.pack(fill="x", padx=24, pady=(0, 6))
            ctk.CTkLabel(warn, text=f"⚠  {low} medication(s) at or below reorder level — immediate restock required",
                         font=("Helvetica", 12), text_color=RED).pack(padx=16, pady=8, anchor="w")

        tabs = ctk.CTkTabview(self, fg_color="#1e293b", segmented_button_fg_color="#0f172a",
                               segmented_button_selected_color="#1d4ed8",
                               segmented_button_unselected_color="#0f172a",
                               text_color=TEXT_PRIMARY)
        tabs.pack(fill="both", expand=True, padx=24, pady=(0, 16))
        tabs.add("Inventory")
        tabs.add("Prescriptions")

        # Inventory tab
        inv_cols = [
            ("id",       "ID",            70, "center"),
            ("name",     "Medication",   200, "w"),
            ("category", "Category",     130, "w"),
            ("stock",    "Stock",         80, "center"),
            ("unit",     "Unit",          80, "center"),
            ("price",    "Price (LKR)",   95, "center"),
            ("supplier", "Supplier",     170, "w"),
            ("expiry",   "Expiry",       110, "center"),
            ("reorder",  "Reorder Lvl",  100, "center"),
        ]
        self.inv_tree, _ = make_treeview(tabs.tab("Inventory"), inv_cols, height=16)

        # Prescriptions tab
        prx_cols = [
            ("id",       "Rx ID",         80, "center"),
            ("patient",  "Patient",       200, "w"),
            ("doctor",   "Prescribed By", 190, "w"),
            ("date",     "Date",          110, "center"),
            ("med",      "Medication",    180, "w"),
            ("dosage",   "Dosage",        160, "w"),
            ("duration", "Duration",       90, "center"),
            ("status",   "Status",        100, "center"),
        ]
        self.prx_tree, _ = make_treeview(tabs.tab("Prescriptions"), prx_cols, height=16)

    def refresh(self):
        # Inventory
        for item in self.inv_tree.get_children():
            self.inv_tree.delete(item)
        for i, m in enumerate(MEDICATIONS):
            tag = "lowstock" if m["stock"] <= m["reorder"] else ("even" if i % 2 == 0 else "odd")
            self.inv_tree.insert("", "end",
                values=(m["id"], m["name"], m["category"], m["stock"],
                        m["unit"], f"{m['price']:.2f}", m["supplier"],
                        m["expiry"], m["reorder"]),
                tags=(tag,))
        # Prescriptions
        STATUS_MAP = {"Dispensed": "green", "Pending": "orange"}
        rows = [(p["id"], p["patient"], p["doctor"], p["date"],
                 p["medication"], p["dosage"], p["duration"], p["status"])
                for p in PRESCRIPTIONS]
        load_tree(self.prx_tree, rows, status_col=7, status_map=STATUS_MAP)

    def _add_med(self):
        modal = make_modal("Add Medication", 520, 500)
        ctk.CTkLabel(modal, text="Add New Medication",
                     font=("Helvetica",16,"bold"), text_color=ACCENT).pack(pady=(18,8))
        form = ctk.CTkFrame(modal, fg_color="#1e293b", corner_radius=10)
        form.pack(fill="both", expand=True, padx=20, pady=(0,10))
        entries = {}
        for row,(lbl,key,ph) in enumerate([
            ("Name",         "name",     "e.g. Paracetamol 500mg"),
            ("Category",     "category", "e.g. Analgesic"),
            ("Stock Qty",    "stock",    "e.g. 500"),
            ("Unit",         "unit",     "Tablets / Capsules / Vials"),
            ("Price (LKR)",  "price",    "e.g. 5.00"),
            ("Supplier",     "supplier", "e.g. Astron Ltd"),
            ("Expiry Date",  "expiry",   "YYYY-MM-DD"),
            ("Reorder Level","reorder",  "e.g. 50"),
        ]):
            ctk.CTkLabel(form,text=lbl+":",font=("Helvetica",12),
                         text_color=TEXT_MUTED).grid(row=row,column=0,padx=14,pady=6,sticky="w")
            e=ctk.CTkEntry(form,width=290,placeholder_text=ph,
                            fg_color="#0f172a",border_color="#334155",
                            text_color=TEXT_PRIMARY)
            e.grid(row=row,column=1,padx=(0,14),pady=6,sticky="w")
            entries[key]=e
        def save():
            new_id=f"M{len(MEDICATIONS)+1:03d}"
            try:
                stock=int(entries["stock"].get())
                price=float(entries["price"].get())
                reorder=int(entries["reorder"].get())
            except:
                messagebox.showwarning("Invalid Input","Stock, Price, and Reorder must be numbers.",parent=modal)
                return
            if not entries["name"].get().strip():
                messagebox.showwarning("Missing","Name is required.",parent=modal)
                return
            MEDICATIONS.append({"id":new_id,"name":entries["name"].get().strip(),
                "category":entries["category"].get().strip(),"stock":stock,
                "unit":entries["unit"].get().strip(),"price":price,
                "supplier":entries["supplier"].get().strip(),
                "expiry":entries["expiry"].get().strip(),"reorder":reorder})
            self.refresh()
            modal.destroy()
        ctk.CTkButton(modal,text="Save",command=save,fg_color="#1d4ed8",
                       height=40,font=("Helvetica",13,"bold")).pack(pady=10)


# ─────────────────────────────────────────────────────────────────
# 7. LABORATORY
# ─────────────────────────────────────────────────────────────────
class LabFrame(BaseFrame):
    def __init__(self, parent, app):
        super().__init__(parent, app)
        self.filter_var = ctk.StringVar(value="All")
        self._build()

    def _build(self):
        toolbar = ctk.CTkFrame(self, fg_color="transparent")
        toolbar.pack(fill="x", padx=24, pady=(18, 8))
        section_title(toolbar, "Laboratory & Test Management", pady=(0, 0))
        ctk.CTkButton(toolbar, text="+ New Test Order", width=150, height=36,
                       font=("Helvetica", 13),
                       command=self._new_test).pack(side="right")
        ctk.CTkOptionMenu(toolbar,
                           values=["All", "Pending", "In Progress", "Completed"],
                           variable=self.filter_var, width=140, height=36,
                           command=lambda _: self.refresh()).pack(side="right", padx=8)
        ctk.CTkLabel(toolbar, text="Filter:", font=("Helvetica",12),
                     text_color=TEXT_MUTED).pack(side="right")

        cols = [
            ("id",       "ID",            70, "center"),
            ("patient",  "Patient",      200, "w"),
            ("test",     "Test Type",    180, "w"),
            ("ordered",  "Ordered By",   180, "w"),
            ("date",     "Date",         110, "center"),
            ("status",   "Status",       110, "center"),
            ("result",   "Result",       300, "w"),
        ]
        wrap = ctk.CTkFrame(self, fg_color="transparent")
        wrap.pack(fill="both", expand=True, padx=24, pady=(0, 16))
        self.tree, _ = make_treeview(wrap, cols, height=20)
        self.tree.bind("<Double-1>", self._update_result)

    def refresh(self):
        f = self.filter_var.get()
        data = LAB_TESTS if f == "All" else [t for t in LAB_TESTS if t["status"] == f]
        STATUS_MAP = {"Pending": "orange", "In Progress": "yellow", "Completed": "green"}
        rows = [(t["id"], t["patient"], t["test"], t["ordered_by"],
                 t["date"], t["status"], t["result"]) for t in data]
        load_tree(self.tree, rows, status_col=5, status_map=STATUS_MAP)

    def _update_result(self, event):
        sel = self.tree.focus()
        if not sel:
            return
        tid = self.tree.item(sel)["values"][0]
        test = next((t for t in LAB_TESTS if t["id"] == tid), None)
        if not test:
            return
        modal = make_modal("Update Test Result", 480, 320)
        ctk.CTkLabel(modal, text=f"Update Result — {test['test']}",
                     font=("Helvetica",15,"bold"), text_color=ACCENT).pack(pady=(18,8))
        form = ctk.CTkFrame(modal, fg_color="#1e293b", corner_radius=10)
        form.pack(fill="x", padx=20, pady=(0,10))
        ctk.CTkLabel(form, text="Patient:", font=("Helvetica",12),
                     text_color=TEXT_MUTED).grid(row=0,column=0,padx=14,pady=8,sticky="w")
        ctk.CTkLabel(form, text=test["patient"], font=("Helvetica",12),
                     text_color=TEXT_PRIMARY).grid(row=0,column=1,padx=8,pady=8,sticky="w")
        ctk.CTkLabel(form, text="Status:", font=("Helvetica",12),
                     text_color=TEXT_MUTED).grid(row=1,column=0,padx=14,pady=6,sticky="w")
        status_var = ctk.StringVar(value=test["status"])
        ctk.CTkOptionMenu(form,values=["Pending","In Progress","Completed"],
                           variable=status_var,width=270
                           ).grid(row=1,column=1,padx=(0,14),pady=6,sticky="w")
        ctk.CTkLabel(form, text="Result:", font=("Helvetica",12),
                     text_color=TEXT_MUTED).grid(row=2,column=0,padx=14,pady=6,sticky="w")
        result_entry = ctk.CTkEntry(form, width=270, fg_color="#0f172a",
                                     border_color="#334155", text_color=TEXT_PRIMARY)
        result_entry.insert(0, test["result"])
        result_entry.grid(row=2,column=1,padx=(0,14),pady=6,sticky="w")
        def save():
            test["status"] = status_var.get()
            test["result"] = result_entry.get().strip()
            self.refresh()
            modal.destroy()
        ctk.CTkButton(modal,text="Update",command=save,fg_color="#1d4ed8",
                       height=38,font=("Helvetica",13,"bold")).pack(pady=10)

    def _new_test(self):
        modal = make_modal("New Test Order", 480, 400)
        ctk.CTkLabel(modal, text="Order New Lab Test",
                     font=("Helvetica",16,"bold"), text_color=ACCENT).pack(pady=(18,8))
        form = ctk.CTkFrame(modal, fg_color="#1e293b", corner_radius=10)
        form.pack(fill="both", expand=True, padx=20, pady=(0,10))

        ctk.CTkLabel(form,text="Patient:",font=("Helvetica",12),
                     text_color=TEXT_MUTED).grid(row=0,column=0,padx=14,pady=7,sticky="w")
        p_var = ctk.StringVar(value=PATIENTS[0]["name"])
        ctk.CTkOptionMenu(form,values=[p["name"] for p in PATIENTS],
                           variable=p_var,width=280
                           ).grid(row=0,column=1,padx=(0,14),pady=7,sticky="w")

        ctk.CTkLabel(form,text="Test Type:",font=("Helvetica",12),
                     text_color=TEXT_MUTED).grid(row=1,column=0,padx=14,pady=7,sticky="w")
        test_types = ["Full Blood Count","Lipid Profile","Blood Glucose (FBS)",
                      "Liver Function Test","Kidney Function Test","ECG",
                      "X-Ray","MRI","Ultrasound","Urine Full Report",
                      "Thyroid Function Test","Complete Metabolic Panel"]
        t_var = ctk.StringVar(value=test_types[0])
        ctk.CTkOptionMenu(form,values=test_types,variable=t_var,width=280
                           ).grid(row=1,column=1,padx=(0,14),pady=7,sticky="w")

        ctk.CTkLabel(form,text="Ordered By:",font=("Helvetica",12),
                     text_color=TEXT_MUTED).grid(row=2,column=0,padx=14,pady=7,sticky="w")
        d_var = ctk.StringVar(value=DOCTORS[0]["name"])
        ctk.CTkOptionMenu(form,values=[d["name"] for d in DOCTORS],
                           variable=d_var,width=280
                           ).grid(row=2,column=1,padx=(0,14),pady=7,sticky="w")

        ctk.CTkLabel(form,text="Date:",font=("Helvetica",12),
                     text_color=TEXT_MUTED).grid(row=3,column=0,padx=14,pady=7,sticky="w")
        date_e = ctk.CTkEntry(form,width=280,placeholder_text="YYYY-MM-DD",
                               fg_color="#0f172a",border_color="#334155",
                               text_color=TEXT_PRIMARY)
        date_e.insert(0, datetime.now().strftime("%Y-%m-%d"))
        date_e.grid(row=3,column=1,padx=(0,14),pady=7,sticky="w")

        def save():
            new_id = f"L{len(LAB_TESTS)+1:03d}"
            LAB_TESTS.append({"id":new_id,"patient":p_var.get(),"test":t_var.get(),
                "ordered_by":d_var.get(),"date":date_e.get().strip(),
                "status":"Pending","result":""})
            self.refresh()
            modal.destroy()
        ctk.CTkButton(modal,text="Order Test",command=save,fg_color="#1d4ed8",
                       height=40,font=("Helvetica",13,"bold")).pack(pady=10)


# ─────────────────────────────────────────────────────────────────
# 8. BILLING
# ─────────────────────────────────────────────────────────────────
class BillingFrame(BaseFrame):
    def __init__(self, parent, app):
        super().__init__(parent, app)
        self._build()

    def _build(self):
        toolbar = ctk.CTkFrame(self, fg_color="transparent")
        toolbar.pack(fill="x", padx=24, pady=(18, 8))
        section_title(toolbar, "Billing & Payment Management", pady=(0, 0))
        ctk.CTkButton(toolbar, text="+ Generate Bill", width=150, height=36,
                       font=("Helvetica", 13),
                       command=self._new_bill).pack(side="right")

        # Summary cards
        stats = ctk.CTkFrame(self, fg_color="transparent")
        stats.pack(fill="x", padx=24, pady=(0, 8))
        for i in range(4):
            stats.columnconfigure(i, weight=1)
        total_rev  = sum(b["paid"] for b in BILLS)
        total_due  = sum(b["balance"] for b in BILLS)
        paid_count = sum(1 for b in BILLS if b["status"] == "Paid")
        unpaid     = sum(1 for b in BILLS if b["status"] == "Unpaid")
        stat_card(stats, "Total Revenue",  f"LKR {total_rev:,.0f}", "Collected", GREEN,   0, 0)
        stat_card(stats, "Outstanding",    f"LKR {total_due:,.0f}", "Pending",   RED,     1, 0)
        stat_card(stats, "Fully Paid",     paid_count,              "Bills",     ACCENT,  2, 0)
        stat_card(stats, "Unpaid Bills",   unpaid,                  "Bills",     ORANGE,  3, 0)

        cols = [
            ("id",       "Bill ID",       80, "center"),
            ("patient",  "Patient",      210, "w"),
            ("date",     "Date",         110, "center"),
            ("consult",  "Consult (LKR)",110, "center"),
            ("lab",      "Lab (LKR)",     90, "center"),
            ("med",      "Med (LKR)",     90, "center"),
            ("total",    "Total (LKR)",  110, "center"),
            ("paid",     "Paid (LKR)",   110, "center"),
            ("balance",  "Balance (LKR)",110, "center"),
            ("status",   "Status",        90, "center"),
        ]
        wrap = ctk.CTkFrame(self, fg_color="transparent")
        wrap.pack(fill="both", expand=True, padx=24, pady=(0, 16))
        self.tree, _ = make_treeview(wrap, cols, height=12)
        self.tree.bind("<Double-1>", self._view_bill)

    def refresh(self):
        STATUS_MAP = {"Paid":"green","Partial":"orange","Unpaid":"red"}
        rows = [(b["id"],b["patient"],b["date"],
                 f"{b['consult_fee']:,.0f}",f"{b['lab_fee']:,.0f}",f"{b['med_fee']:,.0f}",
                 f"{b['total']:,.0f}",f"{b['paid']:,.0f}",f"{b['balance']:,.0f}",
                 b["status"]) for b in BILLS]
        load_tree(self.tree, rows, status_col=9, status_map=STATUS_MAP)

    def _view_bill(self, event):
        sel = self.tree.focus()
        if not sel:
            return
        bid = self.tree.item(sel)["values"][0]
        bill = next((b for b in BILLS if b["id"] == bid), None)
        if not bill:
            return
        modal = make_modal("Bill Details", 460, 460)
        ctk.CTkLabel(modal, text=f"Bill — {bill['id']}",
                     font=("Helvetica",16,"bold"), text_color=ACCENT).pack(pady=(20,10))
        form = ctk.CTkFrame(modal, fg_color="#1e293b", corner_radius=10)
        form.pack(fill="both", expand=True, padx=20, pady=(0,10))
        items = [
            ("Patient",             bill["patient"]),
            ("Date",                bill["date"]),
            ("Consultation Fee",    f"LKR {bill['consult_fee']:,.2f}"),
            ("Lab Fee",             f"LKR {bill['lab_fee']:,.2f}"),
            ("Medication Fee",      f"LKR {bill['med_fee']:,.2f}"),
            ("",                    ""),
            ("TOTAL",               f"LKR {bill['total']:,.2f}"),
            ("Paid",                f"LKR {bill['paid']:,.2f}"),
            ("Balance Due",         f"LKR {bill['balance']:,.2f}"),
            ("Status",              bill["status"]),
        ]
        for i,(lbl,val) in enumerate(items):
            if not lbl:
                ctk.CTkFrame(form,height=1,fg_color="#334155").grid(
                    row=i,column=0,columnspan=2,padx=14,pady=2,sticky="ew")
                continue
            color = ACCENT if lbl == "TOTAL" else TEXT_PRIMARY
            ctk.CTkLabel(form,text=lbl+":",font=("Helvetica",12),
                         text_color=TEXT_MUTED).grid(row=i,column=0,padx=16,pady=5,sticky="w")
            ctk.CTkLabel(form,text=val,font=("Helvetica",12,"bold" if lbl=="TOTAL" else "normal"),
                         text_color=color).grid(row=i,column=1,padx=8,pady=5,sticky="w")
        ctk.CTkButton(modal,text="Close",command=modal.destroy,
                       fg_color="#1d4ed8").pack(pady=(0,16))

    def _new_bill(self):
        modal = make_modal("Generate Bill", 480, 480)
        ctk.CTkLabel(modal, text="Generate New Bill",
                     font=("Helvetica",16,"bold"), text_color=ACCENT).pack(pady=(18,8))
        form = ctk.CTkFrame(modal, fg_color="#1e293b", corner_radius=10)
        form.pack(fill="both", expand=True, padx=20, pady=(0,10))

        ctk.CTkLabel(form,text="Patient:",font=("Helvetica",12),
                     text_color=TEXT_MUTED).grid(row=0,column=0,padx=14,pady=7,sticky="w")
        p_var = ctk.StringVar(value=PATIENTS[0]["name"])
        ctk.CTkOptionMenu(form,values=[p["name"] for p in PATIENTS],
                           variable=p_var,width=270
                           ).grid(row=0,column=1,padx=(0,14),pady=7,sticky="w")

        entries = {}
        for row,(lbl,key,ph) in enumerate([
            ("Consult Fee (LKR)", "consult", "e.g. 2500"),
            ("Lab Fee (LKR)",     "lab",     "e.g. 1800"),
            ("Med Fee (LKR)",     "med",     "e.g. 500"),
            ("Amount Paid (LKR)", "paid",    "e.g. 4800"),
        ], start=1):
            ctk.CTkLabel(form,text=lbl+":",font=("Helvetica",12),
                         text_color=TEXT_MUTED).grid(row=row,column=0,padx=14,pady=7,sticky="w")
            e=ctk.CTkEntry(form,width=270,placeholder_text=ph,
                            fg_color="#0f172a",border_color="#334155",
                            text_color=TEXT_PRIMARY)
            e.grid(row=row,column=1,padx=(0,14),pady=7,sticky="w")
            entries[key]=e

        def save():
            try:
                c=float(entries["consult"].get() or 0)
                l=float(entries["lab"].get() or 0)
                m=float(entries["med"].get() or 0)
                p=float(entries["paid"].get() or 0)
            except:
                messagebox.showwarning("Invalid","All fee fields must be numbers.",parent=modal)
                return
            total=c+l+m
            bal=max(0,total-p)
            st="Paid" if bal==0 else ("Partial" if p>0 else "Unpaid")
            new_id=f"B{len(BILLS)+1:03d}"
            BILLS.append({"id":new_id,"patient":p_var.get(),
                "date":datetime.now().strftime("%Y-%m-%d"),
                "consult_fee":c,"lab_fee":l,"med_fee":m,
                "total":total,"paid":p,"balance":bal,"status":st})
            self.refresh()
            modal.destroy()
        ctk.CTkButton(modal,text="Generate Bill",command=save,fg_color="#1d4ed8",
                       height=40,font=("Helvetica",13,"bold")).pack(pady=10)


# ─────────────────────────────────────────────────────────────────
# 9. REPORTS & DASHBOARD
# ─────────────────────────────────────────────────────────────────
class ReportsFrame(BaseFrame):
    def __init__(self, parent, app):
        super().__init__(parent, app)
        self._build()

    def _build(self):
        section_title(self, "Reports & Analytics")

        # Top stats
        stats = ctk.CTkFrame(self, fg_color="transparent")
        stats.pack(fill="x", padx=24, pady=(4, 12))
        for i in range(4):
            stats.columnconfigure(i, weight=1)

        total_rev   = sum(b["paid"] for b in BILLS)
        this_month  = datetime.now().strftime("%Y-%m")
        pts_month   = sum(1 for p in PATIENTS if p["registered"].startswith(this_month))
        tests_done  = sum(1 for t in LAB_TESTS if t["status"] == "Completed")
        occ_pct     = round(sum(1 for r in ROOMS if r["status"]=="Occupied") / len(ROOMS) * 100)

        stat_card(stats, "Revenue (May)",    f"LKR {total_rev:,.0f}", "Collected",   GREEN,   0, 0)
        stat_card(stats, "New Patients",     pts_month,               "This month",  ACCENT,  1, 0)
        stat_card(stats, "Tests Completed",  tests_done,              "This month",  "#a78bfa",2, 0)
        stat_card(stats, "Room Occupancy",   f"{occ_pct}%",           "Of all rooms",ORANGE,  3, 0)

        # Four summary panels
        panels = ctk.CTkFrame(self, fg_color="transparent")
        panels.pack(fill="both", expand=True, padx=24, pady=(0, 16))
        panels.columnconfigure(0, weight=1)
        panels.columnconfigure(1, weight=1)
        panels.rowconfigure(0, weight=1)
        panels.rowconfigure(1, weight=1)

        def make_panel(parent, title, rows_data, headers, r, c):
            pnl = ctk.CTkFrame(parent, fg_color=CARD_BG, corner_radius=10)
            pnl.grid(row=r, column=c, padx=8, pady=8, sticky="nsew")
            ctk.CTkLabel(pnl, text=title, font=("Helvetica",13,"bold"),
                         text_color=ACCENT).pack(anchor="w", padx=14, pady=(12,4))
            # header row
            hdr = ctk.CTkFrame(pnl, fg_color="#0f172a", corner_radius=6)
            hdr.pack(fill="x", padx=10, pady=(0,2))
            for h in headers:
                ctk.CTkLabel(hdr, text=h, font=("Helvetica",11,"bold"),
                             text_color=TEXT_MUTED).pack(side="left", padx=10, pady=4)
            for vals in rows_data:
                row_frame = ctk.CTkFrame(pnl, fg_color="transparent")
                row_frame.pack(fill="x", padx=10)
                for v in vals:
                    ctk.CTkLabel(row_frame, text=str(v), font=("Helvetica",11),
                                 text_color=TEXT_PRIMARY).pack(side="left", padx=10, pady=3)

        # Panel 1: Appointment types
        from collections import Counter
        type_counts = Counter(a["type"] for a in APPOINTMENTS)
        appt_rows = [(t, f"{c} appts") for t, c in type_counts.most_common(5)]
        make_panel(panels, "Appointments by Type", appt_rows, ["Type", "Count"], 0, 0)

        # Panel 2: Doctor workload
        doc_appts = Counter(a["doctor"] for a in APPOINTMENTS)
        doc_rows = [(name.replace("Dr. ",""), f"{c}") for name, c in doc_appts.most_common(6)]
        make_panel(panels, "Doctor Workload", doc_rows, ["Doctor", "Appointments"], 0, 1)

        # Panel 3: Ward occupancy
        ward_stats = {}
        for r in ROOMS:
            w = r["ward"]
            if w not in ward_stats:
                ward_stats[w] = {"total":0,"occupied":0}
            ward_stats[w]["total"] += 1
            if r["status"] == "Occupied":
                ward_stats[w]["occupied"] += 1
        ward_rows = [(w, f"{d['occupied']}/{d['total']} beds") for w,d in ward_stats.items()]
        make_panel(panels, "Ward Occupancy", ward_rows, ["Ward", "Occupancy"], 1, 0)

        # Panel 4: Revenue breakdown
        rev_rows = [
            ("Consultation", f"LKR {sum(b['consult_fee'] for b in BILLS):,.0f}"),
            ("Laboratory",   f"LKR {sum(b['lab_fee'] for b in BILLS):,.0f}"),
            ("Medications",  f"LKR {sum(b['med_fee'] for b in BILLS):,.0f}"),
            ("Total Billed", f"LKR {sum(b['total'] for b in BILLS):,.0f}"),
            ("Collected",    f"LKR {sum(b['paid'] for b in BILLS):,.0f}"),
            ("Outstanding",  f"LKR {sum(b['balance'] for b in BILLS):,.0f}"),
        ]
        make_panel(panels, "Revenue Breakdown", rev_rows, ["Category", "Amount"], 1, 1)

    def refresh(self):
        pass  # Static build, no live data update needed for screenshots


# ─────────────────────────────────────────────────────────────────
# 10. SEARCH
# ─────────────────────────────────────────────────────────────────
class SearchFrame(BaseFrame):
    def __init__(self, parent, app):
        super().__init__(parent, app)
        self._build()

    def _build(self):
        section_title(self, "Global Search")

        # Search bar
        search_bar = ctk.CTkFrame(self, fg_color="transparent")
        search_bar.pack(fill="x", padx=24, pady=(4, 12))

        self.search_var = ctk.StringVar()
        search_entry = ctk.CTkEntry(
            search_bar, textvariable=self.search_var,
            placeholder_text="Search across all modules...",
            height=44, font=("Helvetica", 14),
            fg_color="#1e293b", border_color="#334155",
            text_color=TEXT_PRIMARY)
        search_entry.pack(side="left", fill="x", expand=True, padx=(0, 8))
        search_entry.bind("<Return>", lambda e: self._search())

        self.category_var = ctk.StringVar(value="All")
        ctk.CTkOptionMenu(search_bar,
                           values=["All","Patients","Doctors","Appointments","Medications","Bills"],
                           variable=self.category_var, width=150, height=44
                           ).pack(side="left", padx=(0, 8))
        ctk.CTkButton(search_bar, text="Search", width=100, height=44,
                       font=("Helvetica", 13, "bold"),
                       command=self._search).pack(side="left")

        # Results label
        self.result_label = ctk.CTkLabel(self, text="Enter a search term and press Search",
                                          font=("Helvetica", 12), text_color=TEXT_MUTED)
        self.result_label.pack(anchor="w", padx=24, pady=(0, 4))

        # Dynamic results treeview container
        self.tree_wrap = ctk.CTkFrame(self, fg_color="transparent")
        self.tree_wrap.pack(fill="both", expand=True, padx=24, pady=(0, 16))
        self.result_tree = None

    def _search(self):
        query = self.search_var.get().strip().lower()
        category = self.category_var.get()

        # Clear previous tree
        for w in self.tree_wrap.winfo_children():
            w.destroy()
        self.result_tree = None

        if not query:
            self.result_label.configure(text="Enter a search term and press Search")
            return

        results = []
        col_defs = []

        if category in ("All", "Patients"):
            for p in PATIENTS:
                if any(query in str(v).lower() for v in p.values()):
                    results.append(("Patient", p["id"], p["name"], p["age"],
                                    p["gender"], p["blood_group"], p["contact"]))
            if category == "Patients" or (results and category == "All"):
                col_defs = [
                    ("cat","Type",80,"center"),("id","ID",70,"center"),
                    ("name","Name",200,"w"),("age","Age",50,"center"),
                    ("gender","Gender",80,"center"),("blood","Blood Grp",80,"center"),
                    ("contact","Contact",120,"center"),
                ]

        if category in ("All","Doctors"):
            for d in DOCTORS:
                if any(query in str(v).lower() for v in d.values()):
                    results.append(("Doctor", d["id"], d["name"],
                                    d["specialty"], d["department"],
                                    d["contact"], d["status"]))
            if category == "Doctors":
                col_defs = [
                    ("cat","Type",80,"center"),("id","ID",70,"center"),
                    ("name","Name",200,"w"),("spec","Specialty",150,"w"),
                    ("dept","Department",140,"w"),("contact","Contact",120,"center"),
                    ("status","Status",90,"center"),
                ]

        if category in ("All","Appointments"):
            for a in APPOINTMENTS:
                if any(query in str(v).lower() for v in a.values()):
                    results.append(("Appointment", a["id"], a["patient"],
                                    a["doctor"], a["date"], a["type"], a["status"]))
            if category == "Appointments":
                col_defs = [
                    ("cat","Type",100,"center"),("id","ID",70,"center"),
                    ("patient","Patient",200,"w"),("doctor","Doctor",180,"w"),
                    ("date","Date",110,"center"),("type","Type",130,"center"),
                    ("status","Status",110,"center"),
                ]

        if category in ("All","Medications"):
            for m in MEDICATIONS:
                if any(query in str(v).lower() for v in m.values()):
                    results.append(("Medication", m["id"], m["name"],
                                    m["category"], m["stock"], m["unit"],
                                    m["expiry"]))
            if category == "Medications":
                col_defs = [
                    ("cat","Type",90,"center"),("id","ID",70,"center"),
                    ("name","Name",200,"w"),("cat2","Category",130,"w"),
                    ("stock","Stock",80,"center"),("unit","Unit",80,"center"),
                    ("expiry","Expiry",110,"center"),
                ]

        if category in ("All","Bills"):
            for b in BILLS:
                if any(query in str(v).lower() for v in b.values()):
                    results.append(("Bill", b["id"], b["patient"],
                                    b["date"], f"LKR {b['total']:,.0f}",
                                    f"LKR {b['paid']:,.0f}", b["status"]))
            if category == "Bills":
                col_defs = [
                    ("cat","Type",70,"center"),("id","ID",80,"center"),
                    ("patient","Patient",200,"w"),("date","Date",110,"center"),
                    ("total","Total (LKR)",110,"center"),("paid","Paid (LKR)",110,"center"),
                    ("status","Status",90,"center"),
                ]

        if category == "All":
            col_defs = [
                ("cat","Module",110,"center"),("id","ID",80,"center"),
                ("f1","Name / Patient",210,"w"),("f2","Detail 1",160,"w"),
                ("f3","Detail 2",130,"w"),("f4","Detail 3",110,"center"),
                ("f5","Status / Extra",120,"center"),
            ]

        self.result_label.configure(
            text=f"{len(results)} result(s) found for '{query}'" if results
            else f"No results found for '{query}'"
        )

        if not col_defs:
            col_defs = [
                ("cat","Module",110,"center"),("id","ID",80,"center"),
                ("f1","Name / Patient",210,"w"),("f2","Detail 1",160,"w"),
                ("f3","Detail 2",130,"w"),("f4","Detail 3",110,"center"),
                ("f5","Status / Extra",120,"center"),
            ]

        self.result_tree, _ = make_treeview(self.tree_wrap, col_defs, height=20)
        if results:
            load_tree(self.result_tree, results)

    def refresh(self):
        pass


# ─────────────────────────────────────────────────────────────────
# ENTRY POINT
# ─────────────────────────────────────────────────────────────────
if __name__ == "__main__":
    app = LoginApp()
    app.mainloop()
