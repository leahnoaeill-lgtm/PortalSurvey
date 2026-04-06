# Arc Connect Provider Dashboard
## R&D Kickoff Brief — Pre-Read for Brainstorming Session

**Prepared for:** R&D Team
**Date:** March 31, 2026
**Read time:** ~15 minutes
**Action:** Read before our kickoff. Come ready with ideas, questions, and "what if..." thinking.

---

## Why Are We Here?

We built Arc Connect to put therapy management in the patient's hands. **It's working.** Patients are tracking BiWaze Cough and Clear sessions, syncing vitals, generating reports, and even sharing progress through Reflections.

But here's the gap:

> **The people responsible for managing these patients — the HMEs and Home Health Companies — are flying blind.**

Right now, an HME managing 200 BiWaze patients has no way to know that Mrs. Garcia hasn't done a Cough session in 7 days — until someone calls her. They can't see that Mr. Smith's peak expiratory flow has been declining for two weeks. They're tracking circuit replacements on spreadsheets. They're onboarding new patients with fax machines.

**We're going to fix all of that — and then some.**

---

## The Opportunity

```
┌─────────────────────────────────────────────────────────────────┐
│                                                                  │
│   TODAY                           TOMORROW                       │
│                                                                  │
│   Patient uses app ──────►  HME has NO visibility                │
│   HME calls patient ─────►  "Are you doing your therapy?"       │
│   Patient says "yes" ─────►  No way to verify                   │
│   Circuit wears out ──────►  Patient calls (maybe)              │
│   New Rx comes in ────────►  Fax ► phone ► fax ► wait ► wait   │
│                                                                  │
│   ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─  │
│                                                                  │
│   Patient uses app ──────►  HME sees EVERYTHING in real-time    │
│   Patient misses therapy ─►  Alert fires automatically          │
│   Circuit coming due ─────►  Patient gets SMS, HME gets email   │
│   New Rx comes in ────────►  Digital intake ► 48hrs ► therapy   │
│   AI spots a trend ───────►  Clinician intervenes BEFORE lapse  │
│                                                                  │
└─────────────────────────────────────────────────────────────────┘
```

**No competitor in the respiratory space offers this.** Not Philips. Not Hill-Rom. Not Monaghan. The HME provider portal is white space — and we have the data advantage because Arc Connect is already collecting the richest therapy dataset in the market.

---

## What We're Building: Arc Connect Provider Dashboard

A web-based portal where HME and Home Health providers log in and manage their entire BiWaze patient population from a single screen.

Think of it in three layers:

```
  Layer 3:  INTELLIGENCE          "The system tells me what to do"
            AI predictions, therapy optimization, population insights
                                    ▲
  Layer 2:  AUTOMATION             "The system does it for me"
            Supply reminders, Rx workflow, alerts, documentation
                                    ▲
  Layer 1:  VISIBILITY             "I can see what's happening"
            Patient census, adherence dashboard, device fleet, reports
```

**Layer 1 is our MVP. Layers 2 and 3 are what make us unbeatable.**

---

## The Epic Map

Here's how this breaks down into Jira Epics. Each Epic is a meaningful chunk of value we can ship, demo, and get feedback on. I've grouped them into three releases, but the brainstorming session is where we pressure-test this sequencing.

---

### RELEASE 1 — "See Your Patients" (MVP)
*Target: 4 months | The minimum viable portal that an HME would actually use daily*

#### EPIC 1: Authentication & Multi-Tenancy
> *As an HME admin, I can log in securely and only see my organization's patients.*

- SSO / email+password with MFA
- Role-based access: Admin, Clinician, Billing, Read-only
- Organization-level data isolation
- HIPAA audit logging from day one
- Session timeout, biometric option

**Sprint estimate:** 2-3 sprints

---

#### EPIC 2: Patient Census
> *As an HME clinician, I can see all my patients and immediately know who needs attention.*

This is the **single most important screen** in the entire portal.

```
┌──────────────────────────────────────────────────────────────────┐
│                                                                   │
│  47 Active Patients                    [+ Add Patient] [Export]   │
│                                                                   │
│  🔍 Search    Filter: [Device ▼] [Status ▼] [Clinician ▼]       │
│                                                                   │
│  ┌───────────────────────────────────────────────────────────┐   │
│  │  🔴  Smith, John      Cough + Clear    28%   3 days ago  │   │
│  │  🔴  Garcia, Ana      Cough             0%   7 days ago  │   │
│  │  🟡  Jones, Mary      Cough            71%   Yesterday   │   │
│  │  🟢  Davis, Robert    Cough + Clear   100%   Today       │   │
│  │  🟢  Wilson, Sarah    Clear            95%   Today       │   │
│  │  🟢  Brown, Mike      Cough + Clear    86%   Today       │   │
│  └───────────────────────────────────────────────────────────┘   │
│                                                                   │
│  Sort by: Name | Adherence ▼ | Last Session | Device | Clinician │
│                                                                   │
│  🔴 < 50%    🟡 50-79%    🟢 ≥ 80%                               │
│                                                                   │
└──────────────────────────────────────────────────────────────────┘
```

Key design questions for brainstorming:
- What's the right default sort? (Worst adherence first? Alphabetical?)
- What other columns would HME staff want at a glance?
- Should we show BiWaze Cough and Clear adherence separately or blended?
- Do we need a "last contacted" field so staff know who's been followed up on?

**Sprint estimate:** 2-3 sprints

---

#### EPIC 3: Patient Detail View
> *As a clinician, I can drill into a patient and see everything the patient sees — and more.*

This is the provider's window into the patient's Arc Connect world:

- **Header:** Demographics, insurance, assigned devices (serial numbers), prescription summary
- **Adherence panel:** 30-day calendar grid (filled/missed circles like the app), rolling % for Cough and Clear independently
- **Therapy metrics:** Last session details — Mode, Cycles, Osc, Set pressures, Measured pressures & flows (we already have this data from the app)
- **Vitals trending:** SpO2 and Heart Rate alongside therapy, exactly like the app's Insights view but from the provider perspective
- **Therapy charts:** The same beautiful pressure/flow graphs from the app — cmH2O, L/min, PEP/OSC phase breakdowns for Clear
- **Timeline:** Chronological view of sessions, alerts, notes, supply orders

What the provider sees that the patient doesn't:
- Notes & clinical annotations
- Alert history & intervention log
- Supply order history
- Insurance/billing status
- Prescription changes over time

**Sprint estimate:** 3-4 sprints

---

#### EPIC 4: Adherence Alerting Engine
> *As a clinician, I get notified when a patient falls off track — without having to check the portal constantly.*

This is the feature that makes the portal **useful even when nobody is logged in.**

| Alert | Trigger | Notification |
|-------|---------|-------------|
| Missed 1 day | No session recorded for prescribed therapy | Yellow flag on census |
| Missed 2 days | 2 consecutive days | Red flag + email to clinician |
| Missed 3+ days | 3+ consecutive days | Red flag + SMS to clinician + email to admin |
| Device gone silent | No Bluetooth sync in 48 hours | Dashboard flag + email |
| Vitals concern | SpO2 trending below 92% over 3+ sessions | Clinical review queue |
| Pressure anomaly | Peak pressure ±20% outside baseline | Clinical review queue |

Configurable per organization. Acknowledgment workflow: see alert → acknowledge → snooze or take action → log outcome.

Key design questions for brainstorming:
- What thresholds matter most to HME clinical staff?
- Should patients be notified when an alert fires on their account? (Transparency vs. anxiety)
- Do we need an escalation chain? (Clinician → supervisor → admin)
- How do we handle weekends and holidays?

**Sprint estimate:** 2-3 sprints

---

#### EPIC 5: Device Fleet Management
> *As an HME admin, I can see every BiWaze device we've deployed and its status.*

- Device registry: serial number, model (Cough/Clear), firmware version
- Assignment: which patient, since when, connectivity status
- Inventory: unassigned devices available for new patients
- History: full chain of custody per device
- Service: warranty dates, maintenance flags

**Sprint estimate:** 2 sprints

---

#### EPIC 6: Report Center
> *As a clinician, I can generate therapy reports for any patient — or all of them at once.*

The app already generates PDF reports. The dashboard extends this:
- Generate reports for any patient without needing their phone
- **Batch reports:** "Generate reports for all patients due for quarterly review"
- Custom date ranges, therapy selection, vitals overlay
- Export to CSV/Excel for the data-minded folks
- Report history: what was generated, when, by whom

**Sprint estimate:** 2 sprints

---

### RELEASE 2 — "Run Your Business" (Workflow Automation)
*Target: +3 months after MVP | Turn the portal from a viewer into an operations tool*

#### EPIC 7: Supply Chain & Reorder Management
> *As an HME coordinator, the system tracks when every patient's supplies are due and handles reminders automatically.*

The big idea:

```
  Patient gets BiWaze ──► System knows circuit replacement = 90 days
        │
        ├── Day 83: Patient gets SMS "Your circuit is due for replacement soon"
        ├── Day 83: Push notification in Arc Connect app
        ├── Day 87: HME staff gets email "7 patients have supplies due this week"
        ├── Day 90: Dashboard shows overdue flag if no reorder confirmed
        └── Day 93: Escalation email to HME admin
```

Supply catalog:
| Supply | BiWaze Device | Replacement Interval |
|--------|--------------|---------------------|
| Patient Circuit | Cough | ~90 days |
| Patient Circuit | Clear | ~90 days |
| Bacterial Filter | Both | ~30 days |
| Mask/Interface | Cough | Per Rx |
| Nebulizer Cup | Clear (w/ NEB) | ~30 days |

Smart twist: factor in **actual usage** — a patient doing 3x/day will wear a circuit faster than 1x/day. The data is already in our system.

Questions for brainstorming:
- Should patients be able to self-reorder from the Arc Connect app? ("Tap here to request a new circuit")
- Can we integrate with HME inventory systems (Brightree, DMEHub)?
- What's the HME's current supply chain workflow we're replacing?

**Sprint estimate:** 3-4 sprints

---

#### EPIC 8: Patient & HME Reminder Engine
> *As an HME manager, I can configure automated reminders for everything — therapy, supplies, insurance, follow-ups.*

Goes beyond supply reminders:

| Reminder | Who | When |
|----------|-----|------|
| "Time for your therapy" | Patient | Configurable daily time |
| "You missed your session yesterday" | Patient | 24h after missed session |
| "Supply reorder due soon" | Patient + HME | Configurable lead time |
| "Insurance re-authorization due" | HME staff | 30 days before auth expires |
| "Quarterly patient review due" | Clinician | Every 90 days |
| "New patient 7-day check-in" | Clinician | 7 days after activation |
| "Device warranty expiring" | HME admin | 60 days before expiry |

Channels: SMS (Twilio), Email (SES), Push notification (Arc Connect app), Dashboard

**Sprint estimate:** 2-3 sprints

---

#### EPIC 9: New Patient Prescription Workflow
> *As an HME intake coordinator, I can take a new prescription from receipt to patient-doing-therapy in under 48 hours — digitally.*

The full workflow:

```
  ┌─────────────────────┐
  │ 1. Rx INTAKE        │  Upload PDF/image, OCR extracts key fields,
  │                     │  or manual entry form
  └────────┬────────────┘
           ▼
  ┌─────────────────────┐
  │ 2. INSURANCE CHECK  │  Auto-verify coverage, flag prior auth needs,
  │                     │  check Medicare/Medicaid eligibility
  └────────┬────────────┘
           ▼
  ┌─────────────────────┐
  │ 3. DOCUMENTATION    │  Auto-generate: Letter of Medical Necessity,
  │    PACKAGE          │  DME Info Form, ICD-10 codes, consent forms,
  │                     │  prior auth request — all pre-filled
  └────────┬────────────┘
           ▼
  ┌─────────────────────┐
  │ 4. DEVICE ASSIGN    │  Pick device from inventory, configure goals
  │    & SCHEDULE       │  per Rx, schedule delivery, generate patient
  │                     │  welcome packet with app QR code
  └────────┬────────────┘
           ▼
  ┌─────────────────────┐
  │ 5. SETUP & GO-LIVE  │  Field tech confirms setup (checklist),
  │                     │  patient pairs device, first session logged,
  │                     │  7-day follow-up auto-scheduled
  └────────┬────────────┘
           ▼
  ┌─────────────────────┐
  │ 6. MONITORING       │  Patient appears in Census with full tracking
  └─────────────────────┘
```

Status board: every new patient sits on a Kanban-style board so intake staff can see exactly where each one is in the pipeline.

This is a **big Epic** — may split into sub-Epics in grooming.

**Sprint estimate:** 4-6 sprints

---

### RELEASE 3 — "Outsmart the Competition" (Game Changers)
*Target: +5 months after Release 2 | The features nobody else has*

#### EPIC 10: AI Adherence Prediction
> *As a clinician, the system warns me about patients likely to stop therapy BEFORE they actually do.*

We're sitting on a goldmine of behavioral data. Every session timestamp, duration, pressure trend, app login, Reflection post, and supply reorder tells a story. An ML model trained on this data can spot the patterns that precede dropout:

**Risk signals:**
- Session frequency declining week-over-week
- Session duration getting shorter
- Skipping specific days consistently (weekend pattern)
- App engagement dropping (fewer logins, no Reflections)
- Vitals improving (patient thinks "I'm fine now")
- Supply reorder overdue (losing engagement with the therapy ecosystem)
- Reflections sentiment: "frustrated", "tired of this"

**Output:** Risk score per patient, ranked list of at-risk patients, recommended intervention type

Questions for brainstorming:
- What other signals would be predictive?
- How do we train the model? (Need baseline data from current app users)
- What interventions actually work? (Call? Text? RT visit? Motivational message?)
- Should the app itself adapt? (More encouragement when risk is high?)

**Sprint estimate:** 4-6 sprints (including model training)

---

#### EPIC 11: Population Health Analytics
> *As an HME director, I can see how my entire patient population is doing — and prove value to payers.*

Dashboard panels:
- **Adherence distribution:** Histogram of all patients — how many at 100%, 80%, 50%, etc.
- **Trend lines:** Organization-wide adherence over weeks/months — are we getting better?
- **Device utilization:** Active vs. idle devices, average sessions per device
- **Clinical correlation:** Adherence % vs. SpO2 improvement (if we can show this, it's powerful for payer conversations)
- **Supply chain health:** Reorder compliance rate, average days overdue
- **Engagement metrics:** App usage, Reflections activity, report generation
- **Financial snapshot:** Revenue per patient, supply revenue, auth success rate

**Sprint estimate:** 3-4 sprints

---

#### EPIC 12: Telehealth Integration
> *As a clinician, I can video-call a patient with their therapy data on my screen.*

One-click from the patient detail page. Patient gets a push notification. Split-screen: video on one side, therapy dashboard on the other. Clinician can review trends during the call, adjust goals, and the visit note saves automatically.

**Sprint estimate:** 3-4 sprints

---

#### EPIC 13: EMR/EHR Integration (FHIR R4)
> *As an HME, therapy data flows into the patient's medical record automatically.*

Bi-directional:
- **In:** Patient demographics, diagnoses, prescriptions from EMR
- **Out:** Adherence summaries, session data, reports as FHIR DocumentReference

Priority targets: Epic (App Orchard), Cerner, Allscripts

**Sprint estimate:** 4-6 sprints

---

#### EPIC 14: Therapy Optimization Suggestions
> *As a clinician, the system suggests therapy adjustments based on data patterns.*

Examples:
- "Peak Exp Flow consistently >250 lpm — consider increasing Exp Pressure"
- "OSC pressure declining over 2 weeks — possible circuit degradation"
- "Patient meeting all targets — candidate for step-down evaluation"

**Note:** This may require FDA regulatory review depending on how prescriptive the suggestions are. We'll need RA input before building.

**Sprint estimate:** 3-4 sprints

---

## The Visual Roadmap

```
Month:  1    2    3    4    5    6    7    8    9   10   11   12
        ├────┼────┼────┼────┼────┼────┼────┼────┼────┼────┼────┤
        │                   │                   │               │
        │◄─ RELEASE 1 ────►│◄─ RELEASE 2 ────►│◄─ RELEASE 3 ─►│
        │  "See Your        │  "Run Your        │  "Outsmart     │
        │   Patients"       │   Business"       │   the          │
        │                   │                   │   Competition" │
        │  E1: Auth         │  E7: Supply Chain │  E10: AI       │
        │  E2: Census       │  E8: Reminders    │  E11: Pop.     │
        │  E3: Patient Det. │  E9: Rx Workflow  │       Health   │
        │  E4: Alerts       │                   │  E12: Tele-    │
        │  E5: Fleet Mgmt   │                   │       health   │
        │  E6: Reports      │                   │  E13: EMR      │
        │                   │                   │  E14: Therapy   │
        │  ▲ MVP Demo       │  ▲ Pilot Expand   │       Opt.     │
        │  to HME partners  │  to 10+ HMEs     │  ▲ Full Launch │
        └───────────────────┴───────────────────┴───────────────┘
```

---

## Ideas to Brainstorm

These are deliberately open-ended. Some may be brilliant. Some may be terrible. That's the point.

### For Patients
- **Gamification:** Badges and streaks in the app tied to adherence milestones. "30-day streak!" — shareable in Reflections. Does the competitive/social motivation improve adherence?
- **Caregiver co-pilot mode:** A caregiver dashboard in the app (not just following via Reflections) with real-time alerts. "Mom missed her 2 PM session."
- **Voice-guided therapy:** "Okay, take a deep breath... cough now..." — audio coaching during BiWaze Clear PEP/OSC phases?
- **Symptom diary:** Quick daily log (cough frequency, mucus color/volume, energy level) that trends alongside therapy data. Clinicians would love this.
- **Wearable integration beyond Apple Health:** Fitbit, Garmin, Oura Ring — sleep quality and activity data correlated with therapy outcomes.

### For HME Providers
- **"Morning briefing" email:** Every day at 7 AM, the HME clinician gets an email: "3 patients missed therapy yesterday. 2 supply orders due this week. 1 new patient in the pipeline." Zero logins required.
- **Patient communication hub:** Secure messaging between HME staff and patient — inside Arc Connect. No more phone tag.
- **Collaborative notes:** Clinician writes a note on a patient — visible to the rest of the HME team. "Spoke with patient, adjusting to 2x/day per Dr. order."
- **Benchmarking:** "Your organization's average adherence is 72%. The Arc Connect network average is 78%." Peer comparison drives improvement.
- **White-label option:** HME sees their own branding on the portal. "Powered by Arc Connect." Builds loyalty.

### For the Business
- **Outcomes reporting for payers:** "Patients using Arc Connect with active HME monitoring show X% better adherence and Y% fewer ER visits." This is how we get payers to encourage BiWaze adoption.
- **Referral network:** Physician refers patient → prescription flows digitally to HME → HME onboards patient → physician sees adherence summaries. Closes the care loop.
- **Data insights product:** Anonymized, aggregated therapy data across the Arc Connect network. What does the typical BiWaze Cough session look like across 10,000 patients? Valuable for clinical research, publications, and device R&D.
- **Integration marketplace:** Third-party developers build on the Arc Connect API — custom reports, specialized analytics, EHR connectors. Ecosystem play.

### Wild Ideas (Dream Big)
- **Predictive maintenance for devices:** Session data patterns that indicate a BiWaze unit is approaching failure before the patient notices.
- **AR-guided setup:** New patient holds phone up to BiWaze device, AR overlay walks them through setup, circuit installation, first session.
- **Clinical trial recruitment:** "You have 12 patients matching the inclusion criteria for the BREATHE-3 study. Would you like to flag them?"
- **Respiratory health score:** A single number (like a credit score) combining adherence, therapy quality, vitals trends, and engagement. "Your respiratory health score is 82/100 — up 5 points this month."

---

## What I Need From You at the Brainstorm

1. **React to the Epics.** Are they right? Wrong? Missing something? Too big? Too small?
2. **Prioritize ruthlessly.** If we could only ship 3 Epics this year, which 3?
3. **Challenge assumptions.** I've assumed things about HME workflows — push back where I'm wrong.
4. **Add to the idea list.** What would YOU want if you were an HME clinician managing 200 patients?
5. **Flag risks early.** What's going to be hard? What do we not know? Where do we need to do discovery first?
6. **Think about data.** What data are we collecting in the app today that we're underutilizing? What data are we NOT collecting that we should be?

---

## Quick Reference: What the App Already Gives Us

For anyone who hasn't used Arc Connect recently, here's what's flowing through our system today:

**BiWaze Cough session data:**
- Mode (Auto/Manual), Profile (A-norm, etc.), Cycle count, Oscillation ON/OFF
- Set values: Pause Pressure, Inspiratory Pressure, Expiratory Pressure (cmH2O)
- Measured: Peak Pressure (cmH2O), Peak Expiratory Flow (lpm)
- Real-time pressure and flow curves (captured during Remote Control sessions)

**BiWaze Clear session data:**
- Mode (full AUTO, etc.), Total duration, Number of phases
- Phase breakdown: PEP duration, OSC duration, NEB duration
- Pressures: PEP (cmH2O), OSC (cmH2O)
- Bar charts of duration and pressure per phase

**Health data (via Apple Health):**
- SpO2 (%) — Mean, Max, Min
- Heart Rate (BPM) — Mean, Max, Min

**Engagement data:**
- Daily goal completion (Cough sessions, Clear sessions, Vest, Breathing, Sleep, Steps)
- Weekly adherence percentages
- App usage patterns
- Reflections posts (text, images, sentiment, social interactions)

**Device data:**
- Serial numbers, connectivity status, last sync timestamp
- Firmware version, linked patient

**This is an incredibly rich dataset.** The dashboard's job is to make it visible and actionable for the people managing these patients.

---

## Appendix: Epic Summary Card (for Jira Setup)

| Epic | Release | Sprint Est. | Key Value |
|------|---------|-------------|-----------|
| E1: Auth & Multi-Tenancy | R1 | 2-3 | Secure access, role-based, HIPAA-compliant |
| E2: Patient Census | R1 | 2-3 | Single view of all patients + adherence status |
| E3: Patient Detail View | R1 | 3-4 | Deep-dive into any patient's therapy data |
| E4: Adherence Alerting | R1 | 2-3 | Automatic non-adherence detection + notification |
| E5: Device Fleet Mgmt | R1 | 2 | Track every deployed device + status |
| E6: Report Center | R1 | 2 | Batch report generation + export |
| E7: Supply Chain & Reorder | R2 | 3-4 | Automated supply tracking + patient/HME reminders |
| E8: Reminder Engine | R2 | 2-3 | Configurable reminders across all workflows |
| E9: Rx & Onboarding Workflow | R2 | 4-6 | Digital prescription intake to patient activation |
| E10: AI Adherence Prediction | R3 | 4-6 | Predict dropout before it happens |
| E11: Population Health Analytics | R3 | 3-4 | Org-wide dashboards for clinical + business metrics |
| E12: Telehealth Integration | R3 | 3-4 | Video calls with live therapy data |
| E13: EMR/EHR Integration | R3 | 4-6 | FHIR R4 bi-directional data exchange |
| E14: Therapy Optimization | R3 | 3-4 | Data-driven therapy adjustment suggestions |

**Total estimated sprints (2-week sprints):** 36-50 sprints across all releases

---

*Bring your ideas. Bring your skepticism. Let's build something HMEs can't live without.*
