# Arc Connect Provider Dashboard — R&D Project Plan

**Document Owner:** R&D Team, ABM Respiratory Care
**Version:** 1.0 | **Date:** March 31, 2026
**Classification:** Internal — Confidential
**Platform:** Arc Connect Dashboard (Web Portal for HME/Home Health Providers)

---

## Executive Summary

Arc Connect today is a **patient-facing mobile app** that pairs via Bluetooth with BiWaze Cough and BiWaze Clear systems, enabling patients and caregivers to track respiratory therapy sessions, view adherence, sync health data (SpO2, Heart Rate), generate PDF reports, and share reflections within a social support network.

**What's missing is the other half of the equation:** a centralized, web-based **Provider Dashboard** that gives Home Health Companies, HME/DME suppliers, and clinical teams a real-time window into their entire patient population — turning scattered PDF reports and phone calls into a unified command center.

This document lays out a phased plan to stand up that portal, starting with the essentials and progressively adding game-changing capabilities that will differentiate ABM Respiratory Care in the market.

---

## Table of Contents

1. [Current State Analysis](#1-current-state-analysis)
2. [Vision & Strategic Goals](#2-vision--strategic-goals)
3. [Architecture Overview](#3-architecture-overview)
4. [Phase 1 — Foundation: Patient Management Portal](#phase-1--foundation-patient-management-portal-months-1-4)
5. [Phase 2 — Operational Excellence: Supply Chain & Workflow Automation](#phase-2--operational-excellence-supply-chain--workflow-automation-months-5-7)
6. [Phase 3 — Game Changers: Intelligence & Differentiation](#phase-3--game-changers-intelligence--differentiation-months-8-12)
7. [Phase 4 — Ecosystem Expansion](#phase-4--ecosystem-expansion-months-12-18)
8. [POC Specifications](#poc-specifications)
9. [Regulatory & Compliance Considerations](#regulatory--compliance-considerations)
10. [Risk Register](#risk-register)
11. [Success Metrics](#success-metrics)
12. [Technology Stack Recommendations](#technology-stack-recommendations)
13. [Team & Resource Requirements](#team--resource-requirements)

---

## 1. Current State Analysis

### What Arc Connect Mobile App Does Today (v1.1.6)
Based on a thorough review of the app, patient guide, and training materials:

| Feature | Details |
|---------|---------|
| **Device Linking** | QR code pairing with BiWaze Cough and BiWaze Clear via Bluetooth |
| **Dashboard** | Daily progress toward therapy goals (Cough sessions, Clear sessions, Vest treatments, Breathing routines) |
| **Goals Tracking** | Configurable goals — BiWaze Cough (e.g., 3/day), BiWaze Clear (e.g., 1x/day, 10 min/day), Vest (2x/day), Breathing (3x/day), Sleep (6-8 hrs), Steps |
| **Insights** | Day/Week/Month/Year views; Weekly Adherence percentage; Therapy Overview with SpO2, Heart Rate trending; detailed session data (pressures, flow, cycles, modes) |
| **BiWaze Cough Session Data** | Mode (Auto), Profile, Cycle count, Osc ON/OFF, Set Values (Pause/Insp/Exp Pressure), Measured (Peak Pressure, Peak Exp Flow in lpm), real-time pressure/flow curves |
| **BiWaze Clear Session Data** | Mode (full AUTO), Phases (PEP/OSC/NEB), Duration per phase, PEP & OSC pressures (cmH2O), session bar charts |
| **Vitals Integration** | Apple Health Connect — SpO2 (%), Heart Rate (BPM) synced and trended alongside therapy |
| **Report Generation** | PDF reports with date range selection, therapy selection, metric trending (Exp.Flow, Pressure, SpO2, Heart Rate); exportable and shareable |
| **Reflections (Social)** | Post progress/thoughts, attach photos, share Weekly Summary badges, like/comment, privacy controls, follower model |
| **Remote Control** | Bluetooth remote start/pause/stop for BiWaze Cough; real-time curve visualization |
| **Settings** | My Account, My Devices, My Goals, Notifications, Data Sharing, Biometric Security, Privacy/Terms/IFU |

### What's Missing for HME/Home Health Providers
- **No multi-patient view** — providers can't see all their patients in one place
- **No fleet/device management** — no visibility into which serial numbers are assigned where
- **No adherence alerting** — no way to know a patient skipped 3 days until a phone call
- **No supply chain visibility** — circuit replacement, filter changes are manual/calendar-based
- **No prescription workflow** — new patient onboarding is paper/fax-driven
- **No population analytics** — no ability to see trends across a patient cohort
- **No billing/documentation support** — compliance documentation for reimbursement is manual

---

## 2. Vision & Strategic Goals

### The Vision
> **"Give every Home Health Company and HME provider a single screen that tells them exactly which patients need attention right now — and the tools to act on it in seconds."**

### Strategic Goals

| # | Goal | Measurable Outcome |
|---|------|--------------------|
| 1 | **Reduce patient non-adherence** | <5% of patients miss >2 consecutive days without provider awareness |
| 2 | **Automate supply chain** | 80% of circuit/supply reorders triggered automatically |
| 3 | **Streamline new patient onboarding** | Prescription-to-therapy-start in <48 hours (down from 5-10 days) |
| 4 | **Improve clinical outcomes visibility** | Providers can correlate therapy adherence with clinical outcomes for every patient |
| 5 | **Differentiate ABM in the market** | Features no competitor offers — making BiWaze the preferred device for HMEs |

---

## 3. Architecture Overview

### High-Level System Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                    ARC CONNECT ECOSYSTEM                     │
├─────────────────────────────────────────────────────────────┤
│                                                              │
│  ┌──────────────┐    ┌──────────────────────────────────┐   │
│  │  BiWaze Cough │    │       Arc Connect Cloud (API)     │   │
│  │  BiWaze Clear │◄──►│  ┌────────────────────────────┐  │   │
│  └──────┬───────┘    │  │   Patient Data Store (HIPAA) │  │   │
│         │ BLE        │  │   - Therapy Sessions         │  │   │
│         ▼            │  │   - Vitals (SpO2, HR)        │  │   │
│  ┌──────────────┐    │  │   - Adherence Records        │  │   │
│  │  Arc Connect  │    │  │   - Device Registry          │  │   │
│  │  Mobile App   │───►│  │   - Goals & Reflections      │  │   │
│  │  (Patient)    │    │  └────────────┬───────────────┘  │   │
│  └──────────────┘    │               │                    │   │
│                      │               ▼                    │   │
│  ┌──────────────────────────────────────────────────────┐│   │
│  │          NEW: Arc Connect Provider Dashboard          ││   │
│  │  ┌─────────┐ ┌──────────┐ ┌───────────┐ ┌────────┐  ││   │
│  │  │Patient  │ │Adherence │ │Supply     │ │Rx &    │  ││   │
│  │  │Manager  │ │Alerts &  │ │Chain &    │ │Onboard │  ││   │
│  │  │& Census │ │Dashboard │ │Reminders  │ │Workflow│  ││   │
│  │  └─────────┘ └──────────┘ └───────────┘ └────────┘  ││   │
│  │  ┌─────────┐ ┌──────────┐ ┌───────────┐ ┌────────┐  ││   │
│  │  │Fleet &  │ │Population│ │Billing &  │ │Reports │  ││   │
│  │  │Device   │ │Analytics │ │Compliance │ │& Export│  ││   │
│  │  │Mgmt     │ │& AI      │ │Docs       │ │Center  │  ││   │
│  │  └─────────┘ └──────────┘ └───────────┘ └────────┘  ││   │
│  └──────────────────────────────────────────────────────┘│   │
│                      │                                    │   │
│                      │  ┌──────────────────────────────┐  │   │
│                      └─►│   Integration Layer            │  │   │
│                         │  - EMR/EHR (FHIR R4)          │  │   │
│                         │  - Brightree / DMEHub          │  │   │
│                         │  - E-Fax / DocuSign            │  │   │
│                         │  - SMS/Email (Twilio/SES)      │  │   │
│                         └──────────────────────────────┘  │   │
└─────────────────────────────────────────────────────────────┘
```

### Key Architectural Principles
1. **HIPAA-first** — All PHI encrypted at rest (AES-256) and in transit (TLS 1.3); BAA with all cloud vendors
2. **API-driven** — Dashboard consumes the same API layer the mobile app uses, extended with provider-scoped endpoints
3. **Role-based access (RBAC)** — HME Admin, Clinical Staff, Billing, Read-only roles
4. **Multi-tenant** — Each HME/Home Health org is an isolated tenant
5. **Real-time where it matters** — WebSocket for adherence alerts; REST for everything else
6. **Mobile-responsive** — Primary target is desktop, but must work on tablets for field clinicians

---

## Phase 1 — Foundation: Patient Management Portal (Months 1-4)

> **Goal:** Stand up a functional portal that lets an HME manage their BiWaze patient population. This is the "table stakes" phase — the minimum a Home Health Company needs to adopt the platform.

### 1.1 Patient Census & Management

**What it does:** A single view of every patient assigned to the HME, with key status indicators.

**POC Example — Patient List View:**

```
┌──────────────────────────────────────────────────────────────────────────┐
│  Arc Connect Dashboard          [Search patients...]    🔔 3   👤 Admin │
├──────────────────────────────────────────────────────────────────────────┤
│                                                                          │
│  Patient Census (47 active)              [+ Add Patient]  [Export CSV]   │
│                                                                          │
│  Filter: [All ▼] [BiWaze Cough ▼] [BiWaze Clear ▼] [Status ▼]          │
│                                                                          │
│  ┌────────────────────────────────────────────────────────────────────┐  │
│  │ ● Patient Name    │ Device(s)      │ 7-Day Adh. │ Last Session │ ⚠ │  │
│  ├────────────────────────────────────────────────────────────────────┤  │
│  │ 🔴 Smith, John    │ Cough + Clear  │    28%     │ 3 days ago   │ ! │  │
│  │ 🟡 Jones, Mary    │ Cough          │    71%     │ Yesterday    │   │  │
│  │ 🟢 Davis, Robert  │ Cough + Clear  │   100%     │ Today        │   │  │
│  │ 🟢 Wilson, Sarah  │ Clear          │    95%     │ Today        │   │  │
│  │ 🔴 Garcia, Ana    │ Cough          │     0%     │ 7 days ago   │ ! │  │
│  │ 🟢 Brown, Mike    │ Cough + Clear  │    86%     │ Today        │   │  │
│  └────────────────────────────────────────────────────────────────────┘  │
│                                                                          │
│  🔴 Critical (< 50%)  🟡 Needs Attention (50-79%)  🟢 On Track (≥ 80%) │
└──────────────────────────────────────────────────────────────────────────┘
```

**Key fields per patient:**
- Name, DOB, MRN/Account #, Phone, Email
- Assigned device(s) with serial numbers
- Prescription details (frequency, duration, mode)
- 7-day rolling adherence percentage
- Last therapy session timestamp
- Alert flags (non-adherent, device disconnected, supply reorder due)
- Assigned clinician/RT

### 1.2 Individual Patient Detail View

**What it does:** Deep-dive into a single patient — essentially the "provider version" of what the patient sees in the mobile app, but richer.

**POC Example — Patient Detail:**

```
┌──────────────────────────────────────────────────────────────────────────┐
│  ← Back to Census     Smith, John (DOB: 03/15/1958)     MRN: HH-40221  │
├──────────────────────────────────────────────────────────────────────────┤
│                                                                          │
│  ┌─ OVERVIEW ──────────────────────────────────────────────────────────┐ │
│  │ Devices: BiWaze Cough (SN: CNS21A433) + BiWaze Clear (SN: CLR8891) │ │
│  │ Rx: Cough 3x/day Auto Mode | Clear 1x/day 10 min full(AUTO)       │ │
│  │ Start Date: 01/15/2026 | Next Supply Order: 04/05/2026             │ │
│  │ Insurance: Medicare | HME Rep: T. Rodriguez                        │ │
│  └────────────────────────────────────────────────────────────────────┘ │
│                                                                          │
│  ┌─ ADHERENCE (Last 30 Days) ──────────────────────────────────────┐    │
│  │                                                                  │    │
│  │  BiWaze Cough: 28% ████░░░░░░░░░░░░░░░░                        │    │
│  │  BiWaze Clear: 45% █████████░░░░░░░░░░░░                        │    │
│  │                                                                  │    │
│  │  [Daily Grid - 30 days]                                          │    │
│  │  M T W T F S S | M T W T F S S | M T W T F S S | M T W T F S S │    │
│  │  ● ● ○ ● ○ ○ ○ | ○ ● ○ ○ ○ ○ ○ | ● ○ ○ ● ○ ○ ○ | ○ ○ ○ - - - - │    │
│  │  ● = completed  ○ = missed  - = future                          │    │
│  └──────────────────────────────────────────────────────────────────┘    │
│                                                                          │
│  ┌─ THERAPY METRICS ───────────────────────────────────────────────┐    │
│  │  BiWaze Cough (Last Session: Mar 26, 2026 — 3 days ago)        │    │
│  │  Mode: Auto (A-norm) | Cycles: 5 | Osc: ON                     │    │
│  │  Peak Pressure: 46.0 cmH2O | Peak Exp Flow: 295.0 lpm         │    │
│  │  Set: Pause 5.0 / Insp 30.0 / Exp -30.0 cmH2O                 │    │
│  │                                                                  │    │
│  │  BiWaze Clear (Last Session: Mar 24, 2026 — 5 days ago)        │    │
│  │  Mode: full(AUTO) | Phases: 4 | Total: 10 min                  │    │
│  │  PEP: 5 min | OSC: 5 min | NEB: 0 sec                          │    │
│  │  PEP: 0 cmH2O | OSC: 29 cmH2O                                  │    │
│  │                                                                  │    │
│  │  Vitals Trend: SpO2 98.5% (98.0-99.0) | HR 72.4 (58-107) BPM  │    │
│  └──────────────────────────────────────────────────────────────────┘    │
│                                                                          │
│  [View Full Session History]  [Generate Report]  [Contact Patient]       │
└──────────────────────────────────────────────────────────────────────────┘
```

### 1.3 Adherence Dashboard & Alerting

**What it does:** Real-time adherence monitoring with configurable alert thresholds.

**Alert Rules Engine (Configurable per HME):**

| Alert Type | Default Trigger | Notification |
|------------|----------------|--------------|
| Non-adherent — Mild | Missed 1 day | Dashboard flag (yellow) |
| Non-adherent — Moderate | Missed 2 consecutive days | Dashboard flag (red) + email to assigned clinician |
| Non-adherent — Critical | Missed 3+ consecutive days | Dashboard flag (red) + SMS to clinician + email to HME admin |
| Device Disconnected | No sync in 48 hours | Dashboard flag + email |
| Therapy Parameter Anomaly | Peak pressure outside ±20% of baseline | Dashboard flag + clinical review queue |
| Low SpO2 Trend | SpO2 trending below 92% over 3+ sessions | Dashboard alert + clinical review |

### 1.4 Device Fleet Management

**What it does:** Track every BiWaze device the HME has deployed.

**Key capabilities:**
- Device registry: Serial number, model, firmware version, assignment status
- Assignment history: Which patient had which device, when
- Connectivity status: Last Bluetooth sync timestamp per device
- Warranty/service tracking: Purchase date, warranty expiration, service history

### 1.5 Report Center

**What it does:** Provider version of the mobile app's "Send Report" feature — but for any patient, in batch, with additional clinical formatting.

**Capabilities:**
- Generate PDF reports for individual patients (mirrors mobile app format)
- Batch report generation (e.g., "all patients due for quarterly review")
- Custom date ranges with therapy and vitals overlays
- Clinical summary auto-generation (adherence %, avg pressures/flows, vital trends)
- Export to CSV/Excel for population analysis
- Direct-to-EMR push via FHIR (Phase 3)

---

## Phase 2 — Operational Excellence: Supply Chain & Workflow Automation (Months 5-7)

> **Goal:** Automate the operational burden that HMEs deal with daily — supply reordering, patient reminders, and new patient onboarding.

### 2.1 Circuit & Supply Reorder Automation

**The Problem Today:**
BiWaze Cough and BiWaze Clear circuits and accessories need periodic replacement. Today, this relies on HME staff manually tracking calendars or patients calling when something wears out. Missed replacements = therapy interruptions = worse outcomes.

**The Solution:**

```
┌──────────────────────────────────────────────────────────────────────────┐
│  Supply Management Dashboard                                             │
├──────────────────────────────────────────────────────────────────────────┤
│                                                                          │
│  ┌─ UPCOMING REORDERS (Next 30 Days) ─────────────────────────────────┐ │
│  │                                                                     │ │
│  │  ⚠ Smith, John — Patient Circuit (Cough) — Due: Apr 5, 2026       │ │
│  │    Last replaced: Jan 5, 2026 (90 days ago)                        │ │
│  │    [Send Patient Reminder]  [Create Order]  [Snooze 7 days]        │ │
│  │                                                                     │ │
│  │  ⚠ Garcia, Ana — Patient Circuit (Clear) — Due: Apr 8, 2026       │ │
│  │    Last replaced: Jan 8, 2026 (83 days ago)                        │ │
│  │    [Send Patient Reminder]  [Create Order]  [Snooze 7 days]        │ │
│  │                                                                     │ │
│  │  ℹ Wilson, Sarah — Bacterial Filter — Due: Apr 15, 2026            │ │
│  │    Last replaced: Mar 15, 2026 (16 days ago)                       │ │
│  │    [Send Patient Reminder]  [Create Order]  [Snooze 7 days]        │ │
│  └─────────────────────────────────────────────────────────────────────┘ │
│                                                                          │
│  Supply Catalog:                                                         │
│  • Patient Circuit (BiWaze Cough) — Replace every 90 days               │
│  • Patient Circuit (BiWaze Clear) — Replace every 90 days               │
│  • Bacterial Filter — Replace every 30 days                              │
│  • Mask/Interface — Replace per prescription                             │
│  • Nebulizer Cup — Replace every 30 days (Clear w/ NEB)                 │
│                                                                          │
│  Auto-Reminder Settings: [ON] Send patient SMS/email 7 days before due  │
│  Auto-Reminder Settings: [ON] Send HME staff email 3 days before due    │
└──────────────────────────────────────────────────────────────────────────┘
```

**Smart Reorder Logic:**
1. System tracks initial supply date per patient per supply type
2. Applies configurable replacement intervals (e.g., 90 days for circuits)
3. Factors in actual usage (a patient using Cough 3x/day may wear circuits faster than 1x/day)
4. Auto-sends patient reminder (SMS + push notification to Arc Connect app) at configurable lead time
5. Auto-sends HME staff reminder if patient hasn't confirmed order
6. Integrates with HME inventory system (Brightree, etc.) to check stock and create order

### 2.2 Patient & HME Reminder Engine

**Beyond supply reorders, a comprehensive reminder system:**

| Reminder Type | Recipient | Channel | Trigger |
|---------------|-----------|---------|---------|
| Therapy reminder | Patient | Push notification + SMS | Configurable daily time |
| Missed session follow-up | Patient | SMS | 24 hours after missed prescribed session |
| Supply reorder | Patient | SMS + Email + Push | Configurable days before due |
| Supply reorder (HME) | HME staff | Email + Dashboard | Configurable days before due |
| Insurance re-auth | HME staff | Email + Dashboard | 30 days before auth expiration |
| Quarterly review | Clinician | Email + Dashboard | 90 days from last review |
| Device warranty expiration | HME admin | Email + Dashboard | 60 days before expiry |
| New patient follow-up | Clinician | Email + Dashboard | 7 days after initial setup |

### 2.3 New Patient Prescription & Onboarding Workflow

**The Problem Today:**
Getting a new patient from "doctor writes a prescription" to "patient is doing therapy at home" involves faxes, phone calls, insurance verification, equipment delivery, in-home setup, and training. It's slow, error-prone, and poorly tracked.

**The Solution — Digital Prescription Workflow:**

```
Step 1: PRESCRIPTION INTAKE
  ├── Option A: Physician uploads Rx via secure portal/e-fax
  ├── Option B: HME staff enters Rx details manually
  └── Option C: EMR integration pulls Rx automatically (Phase 3)
      │
      ▼
Step 2: INSURANCE VERIFICATION
  ├── Auto-pull patient insurance info
  ├── Check coverage for BiWaze Cough / BiWaze Clear
  ├── Flag if prior authorization needed
  └── Generate supporting documentation package:
      ├── Physician prescription / order
      ├── Diagnosis codes (ICD-10)
      ├── Clinical notes / Letter of Medical Necessity
      ├── Prior therapy history (if available)
      └── Insurance verification results
      │
      ▼
Step 3: ORDER & ASSIGNMENT
  ├── Assign device from HME inventory (serial number)
  ├── Create patient profile in Arc Connect
  ├── Configure therapy goals per prescription
  ├── Schedule delivery/setup appointment
  └── Generate patient welcome packet (QR code for app setup)
      │
      ▼
Step 4: SETUP & ACTIVATION
  ├── Field tech confirms device setup (checklist in portal)
  ├── Patient links device via Arc Connect app
  ├── System confirms Bluetooth pairing + first session
  └── Triggers 7-day new patient follow-up reminder
      │
      ▼
Step 5: ONGOING MONITORING
  └── Patient appears in Census with full tracking
```

**Supporting Documentation Auto-Generator:**
The system generates a **New Patient Documentation Package** containing:
- Prescription summary
- Letter of Medical Necessity (LMN) template pre-filled with patient data
- ICD-10 codes for common diagnoses (e.g., J44.1 COPD with acute exacerbation, G12.21 ALS, J84.10 Pulmonary fibrosis)
- DME Information Form (filled from device assignment)
- Patient consent forms
- Insurance authorization request (pre-filled)

---

## Phase 3 — Game Changers: Intelligence & Differentiation (Months 8-12)

> **Goal:** This is where Arc Connect Dashboard goes from "nice to have" to "we can't run our business without it." These features create stickiness and market differentiation.

### 3.1 AI-Powered Adherence Prediction & Intervention

**Concept:** Use machine learning on the therapy session data to predict which patients are likely to become non-adherent BEFORE they actually stop — and recommend interventions.

**How it works:**

```
┌─────────────────────────────────────────────────────────────────┐
│  ADHERENCE INTELLIGENCE                                          │
├─────────────────────────────────────────────────────────────────┤
│                                                                  │
│  🔮 AT-RISK PATIENTS (Predicted to drop off in next 7 days)     │
│                                                                  │
│  1. Jones, Mary — Risk Score: 78%                                │
│     Signals: Session duration declining 15% week-over-week,      │
│     skipped Saturday sessions 3 weeks running, SpO2 stable       │
│     (may feel "fine" and stop therapy)                            │
│     Recommended: Motivational check-in call                      │
│                                                                  │
│  2. Thompson, Earl — Risk Score: 65%                             │
│     Signals: Switched from 3x/day to 2x/day pattern,            │
│     last Reflection post: "feeling frustrated"                   │
│     Recommended: RT visit to reassess settings, address concerns │
│                                                                  │
│  3. Lee, Patricia — Risk Score: 61%                              │
│     Signals: App not opened in 4 days (usually daily),           │
│     device last synced 3 days ago, no missed sessions yet        │
│     Recommended: Push notification + automated encouragement     │
│                                                                  │
└─────────────────────────────────────────────────────────────────┘
```

**Data Signals for the ML Model:**
- Session frequency trends (declining, sporadic, time-shifting)
- Session duration trends (shorter sessions = potential disengagement)
- Peak pressure / flow trends (declining = potential technique degradation)
- App engagement (login frequency, time in app, report views)
- Reflections sentiment (NLP on free-text posts)
- Vitals trends (improving SpO2 may cause patient to self-discontinue)
- Supply reorder behavior (not reordering on time = losing engagement)
- Day-of-week patterns (weekend dropoffs are a leading indicator)

### 3.2 Population Health Analytics

**What it does:** Aggregate views across the entire patient population — the kind of data that HME executives and clinical directors need.

**POC Dashboard Panels:**

| Panel | Metrics |
|-------|---------|
| **Adherence Overview** | Overall adherence rate, trend over time, distribution histogram |
| **Device Utilization** | Active vs inactive devices, average sessions/device/day, devices needing service |
| **Clinical Outcomes Correlation** | Adherence % vs SpO2 improvement, Adherence % vs hospitalization rate (if integrated with EMR) |
| **Supply Chain Health** | Reorder compliance rate, average days overdue, most common supply gaps |
| **Patient Engagement** | App usage frequency, Reflections activity, report generation rate |
| **Financial Health** | Revenue per patient, supply reorder revenue, insurance auth success rate |

### 3.3 Telehealth Integration

**Concept:** One-click video call from the patient detail view, with therapy data visible to the clinician during the call.

**Workflow:**
1. Clinician clicks "Start Telehealth Visit" on patient detail page
2. Patient receives push notification in Arc Connect app: "Your care team wants to video chat"
3. Video call launches with split screen: left = video, right = patient's therapy dashboard
4. Clinician can review session data, discuss trends, adjust goals IN REAL TIME
5. Visit notes auto-saved to patient record
6. Optional: remote-adjust therapy parameters on BiWaze Cough during call

### 3.4 Intelligent Therapy Optimization Suggestions

**Concept:** Based on session data patterns, the system suggests therapy parameter adjustments.

**Example scenarios:**
- "Patient consistently achieving Peak Exp Flow >250 lpm — consider increasing Exp Pressure for greater airway clearance benefit"
- "Patient's OSC pressure trending down over 2 weeks — possible circuit degradation, recommend circuit replacement"
- "Patient achieving target pressures in Auto mode — may benefit from transitioning to specific prescribed settings for more consistent therapy"

### 3.5 EMR/EHR Integration (FHIR R4)

**Concept:** Bi-directional data exchange with major EMR systems.

**Data flows:**
- **Inbound:** Patient demographics, diagnoses, prescriptions, insurance info
- **Outbound:** Therapy adherence summaries, session data, generated reports as FHIR DocumentReference resources
- **Standards:** HL7 FHIR R4, SMART on FHIR for auth
- **Priority EMRs:** Epic (via App Orchard), Cerner (via Millennium), Allscripts

---

## Phase 4 — Ecosystem Expansion (Months 12-18)

> **Goal:** Extend the platform beyond BiWaze to become the HME's operating system for respiratory care.

### 4.1 Multi-Device Support
- Add support for HFCWO vest therapy devices (Vest Treatments already tracked in app)
- Add support for nebulizer devices
- Generic "manual therapy" tracking for any prescribed respiratory therapy
- Future: pulse oximeters with continuous monitoring (e.g., overnight SpO2)

### 4.2 Patient Self-Service Portal
- Web-based patient portal (complement to mobile app)
- Supply reordering by patient: "Click here to reorder your circuit"
- Insurance card upload and management
- Secure messaging with HME care team
- Appointment scheduling for device setup/training

### 4.3 Payer/Insurance Portal
- Read-only view for insurance case managers
- Automated compliance reporting for continued coverage
- Prior authorization status tracking
- Outcome-based reporting to justify continued therapy

### 4.4 Physician Referral Portal
- Simplified interface for physicians to refer/prescribe
- E-prescribe integration
- Automatic documentation package generation
- Status tracking: "Where is my patient's equipment?"

---

## POC Specifications

### POC 1: Patient Census MVP (Phase 1 — Weeks 1-6)

**Objective:** Prove that we can aggregate patient data from the Arc Connect backend and display it in a multi-patient provider view.

**Scope:**
- Web application with authentication (email/password + MFA)
- Patient list with: name, device type, 7-day adherence %, last session date, status indicator
- Sort/filter by adherence, device type, last session
- Click-through to individual patient detail (read-only view of what the app shows)
- Single HME tenant (hardcoded for POC)

**Technical approach:**
- Frontend: React + TypeScript + Tailwind CSS (or Material UI for rapid prototyping)
- Backend: Node.js/Express or Python/FastAPI — REST API wrapping Arc Connect data store
- Auth: Auth0 or AWS Cognito with HIPAA BAA
- Database: PostgreSQL (provider-specific data) + read access to Arc Connect patient data
- Hosting: AWS (HIPAA-eligible services) or Azure

**Success criteria:**
- [ ] Provider can log in and see a list of 10+ test patients
- [ ] Adherence percentages match what patients see in the mobile app
- [ ] Page load time < 2 seconds for 100 patients
- [ ] HIPAA security assessment passed (encryption, access logging, session timeout)

**Estimated effort:** 2 developers, 6 weeks

---

### POC 2: Adherence Alert Engine (Phase 1 — Weeks 4-8)

**Objective:** Prove real-time (or near-real-time) detection of non-adherence events with configurable notifications.

**Scope:**
- Background service that evaluates adherence rules every hour
- Configurable alert thresholds per patient or per HME
- Email notification delivery for triggered alerts
- Dashboard badge/counter for unacknowledged alerts
- Alert acknowledgment workflow (acknowledge, snooze, escalate)

**Technical approach:**
- Event-driven: AWS Lambda/EventBridge or similar scheduled evaluation
- Rules engine: Simple JSON-configured rules (patient X, therapy Y, threshold Z)
- Notifications: AWS SES (email) + Twilio (SMS) — both HIPAA-eligible with BAA
- State: DynamoDB or PostgreSQL for alert status tracking

**Success criteria:**
- [ ] Alert fires within 2 hours of a patient missing a prescribed session
- [ ] Email delivered to assigned clinician with patient details and adherence context
- [ ] Dashboard shows alert count and list
- [ ] False positive rate < 10% (accounts for timezone, goal changes, etc.)

**Estimated effort:** 1 developer, 4 weeks

---

### POC 3: Supply Reorder Reminder (Phase 2 — Weeks 8-12)

**Objective:** Prove automated supply lifecycle tracking and patient/HME notification.

**Scope:**
- Supply catalog with replacement intervals
- Per-patient supply tracking (initial supply date, last replacement date)
- Automated SMS/email reminders to patients at configurable lead times
- HME dashboard showing upcoming reorders
- Simple "order confirmed" workflow (not full e-commerce)

**Technical approach:**
- Supply data model added to provider database
- Scheduled job (daily) evaluates all patients against replacement schedules
- Twilio for SMS, SES for email
- Dashboard widget for supply management

**Success criteria:**
- [ ] System correctly identifies 5+ test patients with upcoming supply needs
- [ ] Patient receives SMS reminder 7 days before due date
- [ ] HME staff receives email summary of all upcoming reorders weekly
- [ ] Supply status updates when HME marks reorder as completed

**Estimated effort:** 1-2 developers, 4 weeks

---

### POC 4: Prescription Intake & Onboarding (Phase 2 — Weeks 10-16)

**Objective:** Prove a digital workflow from prescription receipt to patient activation.

**Scope:**
- Secure prescription upload (PDF/image) with OCR extraction of key fields
- Manual entry form as fallback
- Checklist-driven onboarding workflow (steps as defined in Phase 2)
- Status tracking ("Rx received" → "Insurance verified" → "Device assigned" → "Delivered" → "Active")
- Auto-generation of documentation package (PDF)

**Success criteria:**
- [ ] HME staff can upload a prescription and system extracts patient name, diagnosis, therapy order
- [ ] Onboarding workflow tracks progress through all 5 steps
- [ ] Documentation package generates in < 30 seconds
- [ ] Time from Rx intake to "ready to deliver" reduced by 50% vs manual process

**Estimated effort:** 2 developers, 6 weeks

---

## Regulatory & Compliance Considerations

### HIPAA Compliance (Non-Negotiable)

| Requirement | Implementation |
|-------------|----------------|
| **Encryption at rest** | AES-256 for all databases, object storage, backups |
| **Encryption in transit** | TLS 1.3 for all API calls, WebSocket connections |
| **Access controls** | RBAC with principle of least privilege; MFA required |
| **Audit logging** | Every data access, modification, and export logged with user ID, timestamp, IP |
| **Business Associate Agreements** | Required with all cloud vendors, notification services, integrations |
| **Breach notification** | Automated detection of anomalous access patterns; incident response plan |
| **Data retention** | Configurable per org; minimum 6 years for Medicare patients |
| **Patient consent** | Explicit consent for data sharing between patient app and provider portal |
| **Right to access** | Patient can request all data held about them (exportable) |

### FDA Considerations

| Topic | Guidance |
|-------|----------|
| **SaMD Classification** | The dashboard is a **clinical decision support tool**. If it only displays data and doesn't make autonomous treatment decisions, it likely falls under FDA enforcement discretion per 21st Century Cures Act Section 3060. However — if we implement therapy optimization suggestions (Phase 3.4), that may push into Class II SaMD territory requiring 510(k). |
| **Recommendation** | Phase 1-2 features are display/workflow tools — low regulatory risk. Phase 3 AI/suggestion features should go through a regulatory assessment with the RA team before development begins. |
| **QMS** | All development should follow IEC 62304 (software lifecycle) and ISO 14971 (risk management) even for non-SaMD features, as a quality best practice. |

### State-Level Considerations
- Some states require additional licensing for telehealth (Phase 3.3)
- DME licensing requirements vary by state — portal should not enable unlicensed distribution
- Data residency requirements for certain states (e.g., some require PHI to stay within US)

---

## Risk Register

| # | Risk | Likelihood | Impact | Mitigation |
|---|------|-----------|--------|------------|
| 1 | **Patient data consent** — patients may not consent to sharing data with HME via portal | Medium | High | Make consent part of app onboarding; clearly explain benefits to patient; make it revocable |
| 2 | **Arc Connect API limitations** — current backend may not support multi-patient queries efficiently | Medium | High | POC 1 will expose this early; plan for API extensions or a read-replica/data warehouse |
| 3 | **HME adoption** — providers may not change workflows | Medium | Medium | Co-design with 2-3 HME partners during Phase 1; iterate on their feedback |
| 4 | **HIPAA breach** — security incident with PHI | Low | Critical | Security-first architecture; penetration testing; incident response plan; cyber insurance |
| 5 | **FDA classification creep** — AI features push into regulated SaMD | Medium | High | Engage RA team before Phase 3 development; design AI features as "suggestions" not "recommendations" |
| 6 | **Integration complexity** — EMR/Brightree integrations take longer than expected | High | Medium | Phase 3 timing is flexible; start integration discovery in Phase 2 |
| 7 | **Competitive response** — competitors launch similar portal | Medium | Medium | Speed to market + deep BiWaze integration creates defensible moat |
| 8 | **Mobile app data model changes** — app updates break dashboard data flow | Medium | Medium | Version the API; dashboard and app teams coordinate release schedules |

---

## Success Metrics

### Phase 1 KPIs (Month 4 checkpoint)

| Metric | Target |
|--------|--------|
| HME partners onboarded (pilot) | 3-5 |
| Patients visible in portal | 200+ |
| Average daily portal logins per HME | 5+ |
| Time to identify non-adherent patient | < 1 hour (vs days today) |
| Provider NPS score | > 40 |

### Phase 2 KPIs (Month 7 checkpoint)

| Metric | Target |
|--------|--------|
| Supply reorder reminders sent | 90% of due reorders |
| Patient response to supply reminders | > 60% reorder within 7 days |
| New patient onboarding time | < 48 hours (Rx to first session) |
| Documentation packages generated | 100% of new patients |

### Phase 3 KPIs (Month 12 checkpoint)

| Metric | Target |
|--------|--------|
| Adherence prediction accuracy | > 70% |
| At-risk interventions triggered | 80% acted on within 24 hours |
| Telehealth visits via portal | 50+ per month across pilot HMEs |
| EMR integration live | 1+ EMR system |

---

## Technology Stack Recommendations

### Recommended Stack (HIPAA-Ready)

| Layer | Technology | Rationale |
|-------|-----------|-----------|
| **Frontend** | React 18 + TypeScript + Tailwind CSS | Widely adopted, large talent pool, component ecosystem |
| **UI Components** | Shadcn/ui or Ant Design Pro | Enterprise-grade data tables, charts, forms |
| **Charting** | Recharts or Apache ECharts | Handles therapy pressure/flow visualization like the mobile app |
| **State Management** | TanStack Query (React Query) | Server-state caching, real-time refetching |
| **Backend API** | Node.js + Express or Python + FastAPI | Fast development; strong typing with TypeScript/Pydantic |
| **Real-time** | WebSocket (Socket.io) or AWS AppSync | For adherence alerts, live device status |
| **Database** | PostgreSQL (RDS) | HIPAA-eligible, relational for complex queries, JSONB for flexible schemas |
| **Cache** | Redis (ElastiCache) | Session management, alert state, dashboard caching |
| **Auth** | Auth0 or AWS Cognito | HIPAA BAA available, RBAC, MFA, SSO support |
| **File Storage** | AWS S3 (encrypted) | Reports, prescription uploads, documentation packages |
| **Notifications** | Twilio (SMS) + AWS SES (Email) + Firebase (Push) | All HIPAA-eligible with BAA |
| **CI/CD** | GitHub Actions + AWS CodePipeline | Automated testing, security scanning, deployment |
| **Infrastructure** | AWS (HIPAA-eligible) | ECS/Fargate for containers, RDS, S3, CloudWatch |
| **Monitoring** | Datadog or AWS CloudWatch | Application performance, error tracking, audit logs |
| **OCR** | AWS Textract | For prescription document parsing (POC 4) |
| **ML/AI** | AWS SageMaker or Python scikit-learn | For adherence prediction models (Phase 3) |

---

## Team & Resource Requirements

### Core Team (Phase 1-2)

| Role | Count | Focus |
|------|-------|-------|
| **Product Manager** | 1 | Requirements, HME partner coordination, backlog |
| **UX Designer** | 1 | Portal design, user research with HME partners |
| **Frontend Developer** | 2 | React dashboard, data visualization |
| **Backend Developer** | 2 | API development, data integration, alerts engine |
| **QA Engineer** | 1 | Functional, security, and HIPAA compliance testing |
| **DevOps/Cloud** | 1 (shared) | HIPAA-compliant infrastructure, CI/CD |
| **Regulatory Affairs** | 1 (advisory) | HIPAA review, FDA classification guidance |

### Phase 3 Additions

| Role | Count | Focus |
|------|-------|-------|
| **Data Scientist / ML Engineer** | 1 | Adherence prediction model |
| **Integration Engineer** | 1 | EMR/FHIR, Brightree, telehealth |

### Estimated Total Investment (Phase 1-2)
- **Team cost:** 8-9 people x 7 months
- **Cloud infrastructure:** ~$3-5K/month (scales with patients)
- **Third-party services:** Auth0/Twilio/etc. ~$1-2K/month
- **Total Phase 1-2 estimate:** Highly dependent on loaded labor costs — discuss with Finance

---

## Appendix A: Competitive Landscape Notes

| Competitor Portal | Strengths | Arc Connect Differentiator |
|-------------------|-----------|---------------------------|
| Philips CoughAssist (now Respironics) | Large install base, hospital-focused | Home Health / HME focus; patient engagement (Reflections); BiWaze-specific data depth |
| Hill-Rom (Baxter) — The Vest portal | Established in HFCWO; clinician reporting | Cough + Clear + Vest combined view; supply automation; Rx workflow |
| Monaghan Aerobika portal | Simple adherence tracking | Richer clinical data (pressures, flows, vitals); AI prediction; full operational workflow |

**Key differentiator:** No competitor offers an integrated portal that combines **clinical adherence monitoring + supply chain automation + prescription workflow + patient engagement (Reflections/social) + AI prediction** in one platform. ABM can own this space.

---

## Appendix B: Quick Wins for Limited Launch

If resources are constrained, here are the highest-impact features to launch first:

1. **Patient Census with Adherence Traffic Light** — The single most-requested feature by every HME
2. **Email Alerts for Non-Adherence** — Zero-UI value; works even if the HME never logs into the portal
3. **Supply Reorder Reminders (SMS to patients)** — Direct revenue impact; patients reorder more consistently
4. **PDF Report Batch Generation** — Saves HME staff hours per week of manual report pulling

These four features alone would justify the portal to an HME partner.

---

*This is a living document. Update it as R&D progresses, pilot feedback comes in, and market conditions evolve.*
