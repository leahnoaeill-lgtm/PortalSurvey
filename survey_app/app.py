import io
import json
import os
import uuid
from datetime import datetime

import openpyxl
import psycopg2
import psycopg2.extras
from flask import Flask, render_template, request, redirect, url_for, flash, jsonify, session, send_file

app = Flask(__name__)
app.secret_key = os.environ.get("SECRET_KEY", "arcconnect-survey-dev-key-2026")

DB_CONFIG = {
    "host": os.environ.get("DB_HOST", "localhost"),
    "database": os.environ.get("DB_NAME", "arcconnect_survey"),
    "user": os.environ.get("DB_USER", "arcconnect"),
    "password": os.environ.get("DB_PASSWORD", "arcconnect2026"),
}


def get_db():
    return psycopg2.connect(**DB_CONFIG)


def init_db():
    conn = get_db()
    cur = conn.cursor()
    with open(os.path.join(os.path.dirname(__file__), "schema.sql")) as f:
        cur.execute(f.read())
    conn.commit()
    cur.close()
    conn.close()


# ---------- SURVEY SECTION DEFINITIONS ----------

SECTIONS = [
    {
        "id": "company_profile",
        "title": "Company Profile",
        "number": 1,
        "fields": [
            {"name": "company_name", "label": "What is your company name?", "type": "text"},
            {"name": "company_locations", "label": "Where is your office / location(s) you serve?", "type": "text"},
            {"name": "patient_count", "label": "How many patients do you currently manage?", "type": "text"},
            {"name": "clinician_count", "label": "How many clinicians/respiratory therapists are on staff?", "type": "text"},
            {"name": "office_staff_count", "label": "How many office/intake/billing staff are on staff?", "type": "text"},
            {
                "name": "equipment_types",
                "label": "What types of respiratory equipment do you currently provide?",
                "type": "checkbox",
                "options": [
                    "Vest / HFCWO (e.g., The Vest, SmartVest, AffloVest)",
                    "Cough Assist / MI-E (e.g., BiWaze Cough, CoughAssist)",
                    "OLE (e.g., BiWaze Clear)",
                    "Nebulizers",
                    "Oxygen concentrators / portable oxygen",
                    "CPAP / BiPAP",
                    "Ventilators / NIV",
                    "Suction machines",
                    "Other",
                ],
            },
            {
                "name": "current_software",
                "label": "What software systems do you currently use for patient management, billing, and scheduling?",
                "type": "textarea",
                "placeholder": "e.g., Brightree, NikoHealth, Bonafide, custom EHR, spreadsheets...",
            },
        ],
    },
    {
        "id": "referral_intake",
        "title": "Prescription & Referral Intake",
        "number": 2,
        "description": "Help us understand how new patients enter your system.",
        "fields": [
            {
                "name": "referral_methods",
                "label": "How do prescriptions/referrals typically arrive at your company?",
                "type": "checkbox",
                "options": [
                    "Fax",
                    "Electronic referral portal",
                    "Phone call from physician's office",
                    "Direct from hospital discharge planner",
                    "Email",
                    "Other",
                ],
            },
            {
                "name": "referral_info_included",
                "label": "What information is typically included on the referral/prescription?",
                "type": "checkbox",
                "options": [
                    "Patient demographics",
                    "Diagnosis / ICD codes",
                    "Specific equipment prescribed",
                    "Insurance information",
                    "Clinical notes / justification",
                    "Pulmonary function test results",
                    "Other",
                ],
            },
            {
                "name": "referral_info_missing",
                "label": "What information is commonly missing from referrals that you have to chase down?",
                "type": "textarea",
            },
            {"name": "intake_role", "label": "Who performs the intake process? (Job title/role)", "type": "text"},
            {
                "name": "intake_steps",
                "label": "What does the intake process involve step-by-step?",
                "type": "textarea",
                "placeholder": "e.g., verify insurance, confirm prescription, contact patient...",
            },
            {
                "name": "intake_duration",
                "label": "How long does a typical intake take from referral received to patient contact?",
                "type": "text",
            },
            {"name": "intake_pain_points", "label": "What are the biggest pain points or bottlenecks in the intake process?", "type": "textarea"},
            {
                "name": "intake_tools",
                "label": "What tools/systems are used during intake?",
                "type": "textarea",
                "placeholder": "e.g., phone, fax, EMR portal, spreadsheets...",
            },
        ],
    },
    {
        "id": "insurance",
        "title": "Insurance Verification & Prior Authorization",
        "number": 3,
        "description": "Help us understand the insurance/payer workflow before equipment is delivered.",
        "fields": [
            {
                "name": "insurance_role",
                "label": "Who handles insurance verification and prior authorization? (Job title/role)",
                "type": "text",
            },
            {
                "name": "insurance_verification_steps",
                "label": "What steps are involved in verifying insurance coverage for respiratory equipment?",
                "type": "textarea",
            },
            {
                "name": "prior_auth_determination",
                "label": "How do you determine if prior authorization is required?",
                "type": "textarea",
            },
            {
                "name": "insurance_pain_points",
                "label": "What are the biggest pain points in the insurance verification/authorization process?",
                "type": "textarea",
            },
        ],
    },
    {
        "id": "scheduling",
        "title": "Scheduling the Home Visit",
        "number": 4,
        "description": "Help us understand how the initial setup visit is coordinated.",
        "fields": [
            {"name": "scheduling_role", "label": "Who schedules the home visit? (Job title/role)", "type": "text"},
            {
                "name": "scheduling_method",
                "label": "How is the home visit scheduled?",
                "type": "textarea",
                "placeholder": "e.g., phone call to patient, scheduling software, text/email...",
            },
            {"name": "scheduling_tools", "label": "What scheduling tool(s) do you use, if any?", "type": "text"},
            {
                "name": "scheduling_lead_time",
                "label": "How far in advance is the visit typically scheduled from the time insurance is verified?",
                "type": "text",
            },
            {
                "name": "scheduling_info_needed",
                "label": "What information does the scheduler need to book the visit?",
                "type": "textarea",
                "placeholder": "e.g., patient availability, clinician availability, equipment readiness, geographic routing...",
            },
            {
                "name": "clinician_assignment_method",
                "label": "How are clinicians assigned to visits?",
                "type": "textarea",
                "placeholder": "e.g., geography, specialization, availability...",
            },
            {"name": "schedule_change_handling", "label": "How are schedule changes or cancellations handled?", "type": "textarea"},
            {"name": "scheduling_pain_points", "label": "What are the biggest pain points in scheduling?", "type": "textarea"},
        ],
    },
    {
        "id": "equipment",
        "title": "Equipment Ordering & Inventory",
        "number": 5,
        "description": "Help us understand how equipment is sourced, ordered, and tracked.",
        "fields": [
            {"name": "equipment_order_role", "label": "Who orders the equipment? (Job title/role)", "type": "text"},
            {
                "name": "equipment_order_method",
                "label": "How is the equipment order placed?",
                "type": "textarea",
                "placeholder": "e.g., online portal, phone, fax to manufacturer/distributor...",
            },
            {
                "name": "equipment_source",
                "label": "Where does the equipment come from?",
                "type": "textarea",
                "placeholder": "e.g., in-house inventory, direct from manufacturer, distributor...",
            },
            {
                "name": "inventory_tracking_method",
                "label": "How do you track equipment inventory?",
                "type": "textarea",
                "placeholder": "e.g., software system, spreadsheet, manual count...",
            },
            {
                "name": "serial_tracking_method",
                "label": "How do you track which serial-numbered devices are assigned to which patients?",
                "type": "textarea",
            },
            {
                "name": "supply_reorder_process",
                "label": "How are consumables and circuits/supplies managed and reordered?",
                "type": "textarea",
            },
            {"name": "supply_reorder_initiator", "label": "Who initiates the supply reorder?", "type": "text"},
            {"name": "supply_need_detection", "label": "How do you know when a patient needs new supplies?", "type": "textarea"},
            {"name": "patient_supply_request_method", "label": "How does the patient request supplies?", "type": "textarea"},
            {
                "name": "equipment_pain_points",
                "label": "What are the biggest pain points in equipment ordering and inventory management?",
                "type": "textarea",
            },
        ],
    },
    {
        "id": "clinician_setup",
        "title": "Clinician Setup & Training",
        "number": 6,
        "description": "Help us understand how clinicians prepare for and conduct the home visit.",
        "fields": [
            {
                "name": "setup_visit_role",
                "label": "Who performs the home setup visit? (Job title/role)",
                "type": "text",
                "placeholder": "e.g., Respiratory Therapist, Home Health Aide...",
            },
            {
                "name": "equipment_knowledge_source",
                "label": "How does the clinician know what equipment to bring to the visit?",
                "type": "textarea",
            },
            {
                "name": "setup_visit_activities",
                "label": "What does a typical home setup visit involve?",
                "type": "checkbox",
                "options": [
                    "Device unboxing and physical setup",
                    "Patient/caregiver training on device use",
                    "Initial therapy session demonstration",
                    "Paperwork / consent signatures",
                    "Assessment of home environment",
                    "Vitals / baseline clinical assessment",
                    "Other",
                ],
            },
            {
                "name": "visit_documentation_method",
                "label": "How is the visit documented?",
                "type": "textarea",
                "placeholder": "e.g., paper forms, tablet/phone app, entered into system later...",
            },
            {"name": "visit_duration", "label": "How long does a typical setup visit take?", "type": "text"},
            {"name": "setup_challenges", "label": "What are the biggest challenges clinicians face during home setup visits?", "type": "textarea"},
            {
                "name": "training_wishlist",
                "label": "What training or resources do you wish clinicians had better access to?",
                "type": "textarea",
            },
        ],
    },
    {
        "id": "billing",
        "title": "Claims & Billing",
        "number": 7,
        "description": "Help us understand the billing and claims submission process.",
        "fields": [
            {"name": "claims_role", "label": "Who submits claims to insurance? (Job title/role)", "type": "text"},
            {
                "name": "claims_system",
                "label": "What system(s) are used for claims submission?",
                "type": "textarea",
                "placeholder": "e.g., Brightree, NikoHealth, clearinghouse, manual CMS-1500...",
            },
            {
                "name": "claims_info_required",
                "label": "What information is required to submit a claim?",
                "type": "checkbox",
                "options": [
                    "Patient demographics and insurance ID",
                    "HCPCS / CPT codes",
                    "ICD-10 diagnosis codes",
                    "Date of service / delivery",
                    "Proof of delivery (POD)",
                    "Physician order / prescription",
                    "Prior authorization number",
                    "CMN / LMN",
                    "Other",
                ],
            },
            {"name": "proof_of_delivery_method", "label": "How is proof of delivery captured and stored?", "type": "textarea"},
            {"name": "common_denial_reasons", "label": "What is the most common reason for claim denials?", "type": "textarea"},
            {"name": "denial_handling_process", "label": "How are denied claims handled and resubmitted?", "type": "textarea"},
            {"name": "billing_pain_points", "label": "What are the biggest pain points in the billing/claims process?", "type": "textarea"},
        ],
    },
    {
        "id": "capped_rental",
        "title": "13-Month Capped Rental Programs",
        "number": 8,
        "description": "Help us understand the ongoing documentation and compliance requirements for capped rental equipment (e.g., Vest/HFCWO).",
        "fields": [
            {
                "name": "capped_rental_role",
                "label": "Who manages the 13-month capped rental documentation and compliance? (Job title/role)",
                "type": "text",
            },
            {
                "name": "milestone_documentation",
                "label": "What documentation is required at each rental period milestone? (e.g., months 1, 4, 7, 10, 13)",
                "type": "textarea",
            },
            {
                "name": "continued_use_collection",
                "label": "How do you collect continued-use/medical-necessity documentation from the referring physician during the rental period?",
                "type": "textarea",
            },
            {
                "name": "usage_data_collection_methods",
                "label": "How do you get usage/adherence data from the patient during the rental period?",
                "type": "checkbox",
                "options": [
                    "Patient self-report (phone call)",
                    "Patient/caregiver logs (paper)",
                    "Device data download at in-person visit",
                    "Remote monitoring / cloud-connected data",
                    "Other",
                ],
            },
            {
                "name": "insurance_data_submitted",
                "label": "What specific data points are submitted to insurance for continued rental justification?",
                "type": "checkbox",
                "options": [
                    "Usage hours / sessions per day",
                    "Frequency of use per week",
                    "Clinical outcomes / symptom improvement",
                    "Physician re-certification of medical necessity",
                    "Hospitalization / exacerbation frequency",
                    "Other",
                ],
            },
            {
                "name": "nonadherence_handling",
                "label": "What happens when a patient is non-adherent — how is that handled with the payer?",
                "type": "textarea",
            },
            {
                "name": "rental_timeline_tracking",
                "label": "How do you track rental period timelines and ensure nothing falls through the cracks?",
                "type": "textarea",
            },
            {
                "name": "capped_rental_challenges",
                "label": "What are the biggest challenges in managing capped rental equipment over the 13-month cycle?",
                "type": "textarea",
            },
        ],
    },
    {
        "id": "provider_comm",
        "title": "Communication with Referring Providers",
        "number": 9,
        "description": "Help us understand how information flows back to the prescribing physician/clinic.",
        "fields": [
            {
                "name": "provider_comm_role",
                "label": "Who communicates back to the referring provider? (Job title/role)",
                "type": "text",
            },
            {
                "name": "provider_comm_method",
                "label": "How is information shared with the referring clinic?",
                "type": "textarea",
                "placeholder": "e.g., fax, EMR portal message, phone call, email, patient portal...",
            },
            {
                "name": "info_shared_with_provider",
                "label": "What information is typically shared with the referring provider?",
                "type": "checkbox",
                "options": [
                    "Confirmation of equipment delivery / setup",
                    "Patient training completion",
                    "Usage / adherence reports",
                    "Clinical outcome data",
                    "Equipment issues or patient concerns",
                    "Supply reorder notifications",
                    "Progress notes from home visits",
                    "Other",
                ],
            },
            {
                "name": "sharing_frequency",
                "label": "How frequently is information shared?",
                "type": "text",
                "placeholder": "e.g., after setup only, monthly, quarterly, on request...",
            },
            {
                "name": "provider_preferred_format",
                "label": "What format does the referring provider prefer to receive information?",
                "type": "textarea",
            },
            {
                "name": "provider_info_wishlist",
                "label": "What information do referring providers wish they received that they don't currently get?",
                "type": "textarea",
            },
            {
                "name": "provider_comm_pain_points",
                "label": "What are the biggest pain points in communicating with referring providers?",
                "type": "textarea",
            },
        ],
    },
    {
        "id": "audits",
        "title": "Audits & Compliance",
        "number": 10,
        "description": "Help us understand your documentation and audit requirements.",
        "fields": [
            {
                "name": "audit_types",
                "label": "What types of audits does your company face?",
                "type": "textarea",
                "placeholder": "e.g., Medicare/Medicaid, private payer, accreditation, internal...",
            },
            {
                "name": "audit_documentation",
                "label": "What data/documentation is typically requested during an audit?",
                "type": "checkbox",
                "options": [
                    "Patient charts / clinical records",
                    "Physician orders / prescriptions",
                    "Proof of delivery",
                    "Prior authorizations",
                    "CMN / LMN documentation",
                    "Device usage / adherence data",
                    "Billing records",
                    "Patient consent forms",
                    "Clinician credentials / training records",
                    "Other",
                ],
            },
            {
                "name": "documentation_storage",
                "label": "How is audit-ready documentation currently stored and retrieved?",
                "type": "textarea",
                "placeholder": "e.g., paper files, scanned PDFs, EMR system...",
            },
            {"name": "audit_retrieval_time", "label": "How long does it typically take to pull records for an audit?", "type": "text"},
            {
                "name": "audit_gaps",
                "label": "What documentation gaps or issues have audits revealed in the past?",
                "type": "textarea",
            },
            {"name": "audit_improvement_wishlist", "label": "What would make audit preparation easier or faster?", "type": "textarea"},
        ],
    },
    {
        "id": "ideal_system",
        "title": "Ideal System & Wishlist",
        "number": 11,
        "description": "Help us understand what the ideal patient management system would look like for your team.",
        "fields": [
            {
                "name": "ideal_system_description",
                "label": "If you could design the perfect system for managing respiratory patients, what would it do?",
                "type": "textarea",
            },
            {
                "name": "top_3_frustrations",
                "label": "What are your top 3 frustrations with your current workflow that technology could solve?",
                "type": "textarea",
            },
            {
                "name": "feature_rankings",
                "label": "Rank the following features by importance (1 = most important, 11 = least important):",
                "type": "ranking",
                "options": [
                    "Real-time patient adherence / usage dashboards",
                    "Automated supply reordering alerts",
                    "Integrated insurance verification and claims",
                    "Digital prescription / referral intake",
                    "Clinician scheduling and route optimization",
                    "Automated reminders for capped rental milestones",
                    "Referring provider portal / automated reporting",
                    "Patient communication tools (text, email, in-app)",
                    "Audit-ready documentation and reporting",
                    "Device inventory and serial number tracking",
                    "AI-driven adherence predictions and intervention alerts",
                    "Device location tracking",
                    "Device programming update",
                    "Device software upgrade",
                ],
            },
            {
                "name": "integration_importance",
                "label": "How important is it that a provider portal integrate with your existing systems? Which ones?",
                "type": "textarea",
            },
            {
                "name": "auto_data_collection_value",
                "label": "Would you find value in a system that automatically collected device usage data and generated reports for insurance, referring providers, and audits?",
                "type": "textarea",
            },
            {"name": "switching_criteria", "label": "What would make you switch from your current system to a new one?", "type": "textarea"},
            {
                "name": "additional_comments",
                "label": "Is there anything else about your workflow, challenges, or needs that we haven't covered?",
                "type": "textarea",
            },
        ],
    },
]

# Contact fields (appended to last section)
CONTACT_FIELDS = [
    {"name": "contact_name", "label": "Your name and title", "type": "text"},
    {"name": "contact_phone", "label": "Phone", "type": "text"},
    {"name": "contact_email", "label": "Email", "type": "text"},
]


# ---------- HELPERS ----------


def log_visitor(page, submitted=False):
    """Log a visitor hit to the database."""
    if "visitor_id" not in session:
        session["visitor_id"] = str(uuid.uuid4())
    conn = get_db()
    cur = conn.cursor()
    cur.execute(
        """INSERT INTO visitor_log (ip_address, user_agent, referrer, page, session_id, submitted)
           VALUES (%s, %s, %s, %s, %s, %s) RETURNING id""",
        (
            request.headers.get("X-Forwarded-For", request.remote_addr),
            request.headers.get("User-Agent", ""),
            request.referrer or "",
            page,
            session["visitor_id"],
            submitted,
        ),
    )
    row_id = cur.fetchone()[0]
    conn.commit()
    cur.close()
    conn.close()
    return row_id


# ---------- ROUTES ----------


@app.route("/")
def index():
    visit_id = log_visitor("/")
    return render_template("index.html", sections=SECTIONS, visit_id=visit_id)


@app.route("/survey")
def survey():
    section_idx = request.args.get("section", 0, type=int)
    section_idx = max(0, min(section_idx, len(SECTIONS) - 1))
    section = SECTIONS[section_idx]
    is_last = section_idx == len(SECTIONS) - 1
    contact_fields = CONTACT_FIELDS if is_last else []
    visit_id = log_visitor(f"/survey?section={section_idx}")
    return render_template(
        "survey.html",
        section=section,
        section_idx=section_idx,
        total_sections=len(SECTIONS),
        sections=SECTIONS,
        is_last=is_last,
        contact_fields=contact_fields,
        visit_id=visit_id,
    )


@app.route("/beacon", methods=["POST"])
def beacon():
    """Receive client-side visitor data from JavaScript."""
    data = request.get_json(silent=True) or {}
    visit_id = data.get("visit_id")
    if not visit_id:
        return jsonify({"ok": False}), 400

    conn = get_db()
    cur = conn.cursor()
    cur.execute(
        """UPDATE visitor_log SET
            screen_width = %s, screen_height = %s,
            viewport_width = %s, viewport_height = %s,
            timezone = %s, language = %s, platform = %s,
            is_touch = %s, color_depth = %s,
            utm_source = %s, utm_medium = %s, utm_campaign = %s,
            utm_term = %s, utm_content = %s, time_on_page_seconds = %s
           WHERE id = %s""",
        (
            data.get("screen_width"), data.get("screen_height"),
            data.get("viewport_width"), data.get("viewport_height"),
            data.get("timezone"), data.get("language"), data.get("platform"),
            data.get("is_touch"), data.get("color_depth"),
            data.get("utm_source"), data.get("utm_medium"), data.get("utm_campaign"),
            data.get("utm_term"), data.get("utm_content"), data.get("time_on_page_seconds"),
            visit_id,
        ),
    )
    conn.commit()
    cur.close()
    conn.close()
    return jsonify({"ok": True})


@app.route("/submit", methods=["POST"])
def submit():
    data = request.form.to_dict(flat=False)

    ip_address = request.headers.get("X-Forwarded-For", request.remote_addr)
    user_agent = request.headers.get("User-Agent", "")
    referrer = request.referrer or ""

    # Build column values from form data
    columns = []
    values = []
    for section in SECTIONS:
        for field in section["fields"]:
            name = field["name"]
            if field["type"] in ("checkbox", "ranking"):
                val = json.dumps(data.get(name, []))
            else:
                vals = data.get(name, [""])
                val = vals[0] if vals else ""
            columns.append(name)
            values.append(val)

    # Contact fields
    for field in CONTACT_FIELDS:
        name = field["name"]
        vals = data.get(name, [""])
        val = vals[0] if vals else ""
        columns.append(name)
        values.append(val)

    # Tracking fields
    columns.extend(["ip_address", "user_agent", "referrer"])
    values.extend([ip_address, user_agent, referrer])

    placeholders = ", ".join(["%s"] * len(columns))
    col_names = ", ".join(columns)
    query = f"INSERT INTO survey_responses ({col_names}) VALUES ({placeholders})"

    conn = get_db()
    cur = conn.cursor()
    cur.execute(query, values)
    conn.commit()
    cur.close()
    conn.close()

    # Mark this session as submitted in visitor log
    log_visitor("/submit", submitted=True)

    return render_template("thank_you.html")


@app.route("/admin")
def admin():
    conn = get_db()
    cur = conn.cursor(cursor_factory=psycopg2.extras.RealDictCursor)
    cur.execute("SELECT * FROM survey_responses ORDER BY submitted_at DESC")
    responses = cur.fetchall()
    # Visitor stats
    cur.execute("SELECT COUNT(DISTINCT session_id) FROM visitor_log")
    total_visitors = cur.fetchone()["count"]
    cur.execute("SELECT COUNT(DISTINCT session_id) FROM visitor_log WHERE submitted = TRUE")
    submitted_visitors = cur.fetchone()["count"]
    # Recent visitors (aggregated by session)
    cur.execute("""
        SELECT session_id, ip_address, user_agent, referrer,
               MIN(visited_at) AS first_visit, MAX(visited_at) AS last_visit,
               MAX(page) AS last_page,
               COUNT(*) AS pages_viewed,
               BOOL_OR(submitted) AS submitted,
               MAX(timezone) AS timezone, MAX(language) AS language,
               MAX(platform) AS platform, BOOL_OR(is_touch) AS is_touch,
               MAX(screen_width) AS screen_width, MAX(screen_height) AS screen_height,
               MAX(utm_source) AS utm_source, MAX(utm_medium) AS utm_medium,
               MAX(utm_campaign) AS utm_campaign,
               SUM(COALESCE(time_on_page_seconds, 0)) AS total_time_seconds
        FROM visitor_log
        GROUP BY session_id, ip_address, user_agent, referrer
        ORDER BY first_visit DESC
        LIMIT 100
    """)
    visitors = cur.fetchall()
    cur.close()
    conn.close()
    return render_template(
        "admin.html",
        responses=responses,
        sections=SECTIONS,
        contact_fields=CONTACT_FIELDS,
        total_visitors=total_visitors,
        submitted_visitors=submitted_visitors,
        visitors=visitors,
    )


@app.route("/admin/export")
def admin_export():
    conn = get_db()
    cur = conn.cursor(cursor_factory=psycopg2.extras.RealDictCursor)
    cur.execute("SELECT * FROM survey_responses ORDER BY submitted_at DESC")
    responses = cur.fetchall()
    cur.close()
    conn.close()

    wb = openpyxl.Workbook()

    # -- Sheet 1: Survey Responses --
    ws = wb.active
    ws.title = "Survey Responses"

    # Build headers from sections
    headers = ["ID", "Submitted At"]
    for section in SECTIONS:
        for field in section["fields"]:
            headers.append(field["label"])
    for field in CONTACT_FIELDS:
        headers.append(field["label"])
    headers.extend(["IP Address", "User Agent", "Referrer"])
    ws.append(headers)

    # Build rows
    for r in responses:
        row = [r["id"], r["submitted_at"].strftime("%Y-%m-%d %H:%M") if r["submitted_at"] else ""]
        for section in SECTIONS:
            for field in section["fields"]:
                val = r.get(field["name"], "")
                if val and field["type"] in ("checkbox", "ranking"):
                    val = str(val).replace("[", "").replace("]", "").replace('"', "")
                row.append(val or "")
        for field in CONTACT_FIELDS:
            row.append(r.get(field["name"], "") or "")
        row.extend([r.get("ip_address", ""), r.get("user_agent", ""), r.get("referrer", "")])
        ws.append(row)

    # Bold headers
    for cell in ws[1]:
        cell.font = openpyxl.styles.Font(bold=True)

    # -- Sheet 2: Visitor Log --
    ws2 = wb.create_sheet("Visitors")
    ws2.append([
        "Session ID", "IP Address", "Referrer", "Page", "Visited At", "Submitted",
        "Screen", "Viewport", "Timezone", "Language", "Platform", "Touch Device",
        "UTM Source", "UTM Medium", "UTM Campaign", "UTM Term", "UTM Content",
        "Time on Page (s)",
    ])

    cur2_conn = get_db()
    cur2 = cur2_conn.cursor(cursor_factory=psycopg2.extras.RealDictCursor)
    cur2.execute("SELECT * FROM visitor_log ORDER BY visited_at DESC LIMIT 1000")
    visitor_rows = cur2.fetchall()
    cur2.close()
    cur2_conn.close()

    for v in visitor_rows:
        screen = f"{v.get('screen_width') or ''}x{v.get('screen_height') or ''}" if v.get("screen_width") else ""
        viewport = f"{v.get('viewport_width') or ''}x{v.get('viewport_height') or ''}" if v.get("viewport_width") else ""
        ws2.append([
            v["session_id"], v["ip_address"], v["referrer"],
            v["page"], v["visited_at"].strftime("%Y-%m-%d %H:%M") if v["visited_at"] else "",
            "Yes" if v["submitted"] else "No",
            screen, viewport,
            v.get("timezone", ""), v.get("language", ""), v.get("platform", ""),
            "Yes" if v.get("is_touch") else "No",
            v.get("utm_source", ""), v.get("utm_medium", ""), v.get("utm_campaign", ""),
            v.get("utm_term", ""), v.get("utm_content", ""),
            v.get("time_on_page_seconds", ""),
        ])
    for cell in ws2[1]:
        cell.font = openpyxl.styles.Font(bold=True)

    output = io.BytesIO()
    wb.save(output)
    output.seek(0)

    return send_file(
        output,
        mimetype="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
        as_attachment=True,
        download_name=f"ArcConnect_Survey_Export_{datetime.now().strftime('%Y%m%d')}.xlsx",
    )


if __name__ == "__main__":
    init_db()
    print("Arc Connect Survey running at http://localhost:5001")
    app.run(debug=True, port=5001)
