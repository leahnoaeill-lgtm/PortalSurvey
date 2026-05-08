# Arc Connect Provider Portal — User Requirements Specification

**Version:** 2.5 draft
**Status:** R&D — Release 1 train baselined for grooming
**Audience:** product management, engineering leads, QA, design, R&D steering committee
**Date:** 2026-05-08

---

## 1. Document overview

This document specifies the user requirements for the **Arc Connect Provider Portal**, a multi-tenant web application that lets HME and home-health organizations manage patients on **BiWaze Cough** (mechanical insufflator-exsufflator) and **BiWaze Clear** (oscillating PEP) respiratory therapy devices, with a manufacturer-side oversight tier for ABMRC.

The portal will ship as a **release train**: Release 1 (MVP HME operational platform), Release 1.1 (e-signature), Release 1.2 (patient engagement + referral network), Release 1.3 (analytics suite), then Release 2 (next major). See §4 for sprint-level allocation.

### 1.1 Where requirements live

The Arc Connect requirements catalog spans four controlled documents per QS00-62567370-14371 §8.10:

| Document | Contains | Where |
|---|---|---|
| **This URS** (User Requirements) | End-user / stakeholder needs in user-voice | `ArcConnect_Portal_User_Requirements.md` |
| **NFR** (Non-Functional Requirements) | System qualities — performance, reliability, operability, compatibility, accessibility, maintainability | `ArcConnect_Portal_NonFunctional_Requirements.md` |
| **CSR** (Cybersecurity Requirements) | Cybersecurity workstream per §8.7 — risk mgmt, asset ID, threat modeling, vulnerability mgmt, security controls, monitoring | `ArcConnect_Portal_Cybersecurity_Requirements.md` |
| **SAC** (Software Architecture Constraints) | Architectural decisions and cross-cutting design primitives | `ArcConnect_Portal_Software_Architecture_Constraints.md` |

`REQ-X.Y` identifiers are unique across all four documents. The **Source Doc** column in §8 Appendix A resolves which document is canonical for any REQ. For backward continuity, the URS body in §5 includes cross-reference stubs for non-URS-canonical requirements; their full bodies live in their canonical document.

Two derivative documents trace from the four parents:

- **SRS** (`ArcConnect_Portal_System_Requirements.md`) — system-voice "shall" Stories derived from every URS / NFR / CSR / SAC requirement, verified by tests
- **Sprint Plan** (`ArcConnect_Portal_Sprint_Plan.md`) — 30-sprint release-train plan
- **Crossreference** (`ArcConnect_Portal_URS_Sprint_Crossreference.md`) — master REQ → Wave → Release → Sprint mapping

### 1.2 Conventions

Each requirement carries a stable identifier (`REQ-X.Y`), a user story narrative, testable acceptance criteria, a MoSCoW priority, and an effort estimate. Dependencies between requirements are explicit so the backlog can be sequenced for implementation.

| Field | Value |
|---|---|
| Effort | **S** (≤3 days) · **M** (1–2 weeks) · **L** (sprint+) |
| Priority | **Must** · **Should** · **Could** (MoSCoW; Won't = out-of-scope, see §3.3) |
| Status workflow | Drafted → Reviewed → Approved → In dev → Done |
| Voice | User / stakeholder ("As a clinician, I need …") — not engineer-voice. Engineer-voice items live in NFR, CSR, or SAC. |

---

## 2. Product overview

### 2.1 Purpose

The portal complements the patient-facing **Arc Connect mobile app** (already in production). Where the mobile app supports the patient and caregiver, the portal supports the **provider**: HMEs and home-health organizations that distribute and clinically supervise BiWaze devices. The portal closes the operational loop: adherence monitoring, device inventory, prescription/Rx workflows, insurance, alerts, patient engagement, referral management, and access auditing.

### 2.2 Tenant model

The portal serves three tenant tiers:

| Tier | Description |
|---|---|
| **ABMRC** | Manufacturer / super-admin tenant. View-only oversight, organization onboarding, BAA lifecycle. |
| **Customer main organization** | Group/regional HME or home-health account that rolls up multiple satellite locations. |
| **Customer satellite location** | Operational tier where clinical workflows happen day-to-day. |

A separate **patient mobile app** (existing codebase) shares the same database; the portal exposes a feature-gating endpoint for it.

### 2.3 Role glossary (Release 1)

Per LD-8, Release 1 has a deliberately minimal role enum. Granular role types (clinician, billing, customer service, account executive, read-only) are deferred to Release 2.

| Role enum | User-facing label | Tier | What they can do in Release 1 |
|---|---|---|---|
| `super_admin` | ABMRC operator | ABMRC | Onboard customers, manage BAA lifecycle, drill into a customer org under signed BAA (read-only). |
| `admin` (in main org) | **Group admin** | Main organization | Network rollup; manage all satellites under their main org; invite/edit/deactivate users at any satellite under their main org; configure org-level settings, alert-rule policy, engagement features, heat-map layers. |
| `admin` (in satellite) | **Satellite-location admin** | Satellite | Manage their own satellite: settings, users, alert rules (when policy is satellite-managed), engagement features, heat-map layers. |
| `user` | **User** | Any non-ABMRC tier | All clinical and operational workflows: view/edit patients, manage Rx and insurance, register and assign devices, view sessions and adherence, acknowledge alerts, manage tasks, reply in inbox, view reports, view heat map. |

**On story narratives:** Several requirement bodies in §5 use job titles like "respiratory therapist," "billing analyst," "customer service representative," or "account executive" to clarify *who in the customer's org* would typically perform the action. In Release 1 these are all `user` from the system's perspective and have identical permissions. The job titles are descriptive, not enum values.

**Release 2 plan (out of Release 1 scope):** A general role-based access control framework with a configurable per-route role allow-list, fine-grained per-action permissions, and a `read_only` audit role.

### 2.4 Canonical product terminology

| Internal term | User-facing label |
|---|---|
| Parent organization | **Main organization** |
| Child organization | **Satellite location** (or "satellite") |
| Parent rollup view | **Network rollup** |
| Parent admin | **Group admin** |

User-facing copy must use the right-hand column consistently.

---

## 3. Constraints

### 3.1 Release 1 locked product decisions

These decisions have been ratified by R&D and product steering. Requirements in this document conform to them; do not introduce new requirements that contradict them without an explicit steering review.

| # | Decision |
|---|---|
| LD-1 | **Adherence calculation window: fixed at 30 days.** Per-org configuration deferred. |
| LD-2 | **Survey customization deferred to Release 2.** Release 1 ships ABMRC's curated 30/60/90-day questions only. |
| LD-3 | **No Inbox SLA alerts in Release 1** (no "no response in N hours" metric). |
| LD-4 | **Mobile-app ↔ portal authentication is not in Release 1 scope.** The mobile app is already in production and shares the database. |
| LD-5 | **OTP rate-limit policy (passwordless auth).** Authentication is passwordless (OTP + SSO + biometric — see Epic E2). OTP resend is rate-limited to once per 60 seconds; an OTP is invalidated after 5 failed entry attempts within its 5-minute validity window, after which the user requests a fresh OTP. No permanent account lockout — failed entries do not accumulate across OTPs. |
| LD-6 | **Document signing: phased delivery across Release 1 → Release 1.1.** Both flows (e-signature from within the portal, or external sign + upload-as-PDF) are required by GA of Release 1.1. **Release 1 ships upload-as-PDF only** — design-partner customers print, sign, scan, and upload BAA + patient consent PDFs in Release 1; e-signature lands in **Release 1.1** (Epic E19). REQ-3.3 / REQ-7.2 acceptance criteria describe the end state (both paths supported); the Sprint Plan owns the timing. Rationale: lets Release 1 ship without the DocuSign/Adobe procurement decision and ~2 sprints of provider-integration risk gating GA. |
| LD-7 | **Notifications: SMS + email only.** No WebSocket browser push. |
| LD-8 | **Minimal role model in Release 1.** The role enum is `super_admin` (ABMRC), `admin` (group or satellite — distinguished by parent_id), and `user` (everyone else, undifferentiated). No clinician / billing / customer-service / account-executive / read-only enum values in Release 1. Granular RBAC is deferred to Release 2. |
| LD-9 | **Devices are added to the portal exclusively via mobile barcode scan.** HME staff use the Arc Connect mobile app's "Link a device" screen to scan the barcode on a BiWaze Cough or BiWaze Clear unit; the captured serial creates an `unassigned` device record in the portal. **There is no manual "Add device" form in the portal**, and serial numbers are never typed by hand. HME staff using the mobile app see only the Link-Device function — no patient-facing features (see REQ-7.1, REQ-7.6). |

### 3.2 Open question (Release 1.1)

**BAA storage encryption** — pending Security/Compliance sign-off:
- Option A: AES-GCM with per-tenant key (KMS-managed)
- Option B: HSM-backed key

Requirements in §E3 (BAA storage) are written to accommodate either; the choice affects cost and implementation effort but not user-visible behavior.

### 3.3 Out of scope for Release 1 (Won't)

| Item | Rationale |
|---|---|
| **Granular RBAC role types beyond `admin` / `user` / `super_admin`** (clinician, billing, customer service, account executive, read-only) | Per LD-8. Deferred to Release 2. Release 1 collapses all non-admin customer-tier users to `user` with identical permissions. |
| Per-tenant theming beyond logo | Scope; revisit post-Release 1. |
| **Translated user interface (any locale beyond en-US)** | Deferred to 2027. Release 1 ships en-US only, but the architecture is built to accept translated strings without redesign — see Epic E20. |
| **GDPR compliance features (data-subject portal, right-of-access export UI, erasure workflow, ROPA admin export, breach notification workflow)** | Deferred to 2027. Release 1 does not ship the user-facing GDPR workflows, but the data model and code structure are forward-compatible — see Epic E20. |
| Bulk patient CSV import | Scope; manual entry sufficient for early customers. |
| **Capped-rental window tracking (Medicare 13-month rental)** | The portal does not track Medicare capped-rental windows; that workflow lives in the customer's billing/DME platform (e.g., Brightree). |
| **BAA expiry / expiration tracking** | BAAs do not have an expiration date — they remain in force from `effective_from` until they are superseded by a new BAA or terminated when the business relationship ends. REQ-3.3 captures this lifecycle (`active` / `superseded` / `terminated`) without expiry warnings. |
| **Manual portal "Add device" form (typed serial entry)** | Per LD-9. Devices enter the fleet only via the mobile app's barcode-scan flow (REQ-7.1). Eliminates re-keying errors and ensures serials match the manufacturer-applied label. |
| **Patient-facing features in the HME mobile experience** | Per LD-9 / REQ-7.6. HME-role mobile users see only the "Link a device" screen. Therapy sessions, mood, surveys, inbox, goals, and education remain patient/caregiver-only surfaces. |
| Device telemetry ingestion endpoint | Separate gateway workstream. |
| Survey question customization | Per LD-2. |
| Inbox SLA "no response in N hours" alerts | Per LD-3. |
| Mobile-app authentication redesign | Per LD-4. |
| Permanent failed-login lockout (no longer applicable — auth is passwordless) | Per LD-5. |
| Email + password authentication | Replaced by OTP + Google/Apple SSO + biometric per Epic E2 (passwordless-only model, see LD-5). |
| TOTP MFA (RFC 6238 authenticator-app codes) | Biometric (REQ-2.5) replaces TOTP for return-session friction reduction; OTP step-up provides MFA-equivalent assurance for first-time sign-ins. |
| SAML 2.0 SSO | Arc Connect uses Google/Apple consumer SSO (REQ-2.2). Enterprise SAML is not in Release 1 and is not on the Release 1.x roadmap. |
| Browser push notifications | Per LD-7. |

---

## 4. Implementation phasing

The 22 epics below are delivered as a **release train** across 30 sprints (~14 months). Release 1 ships the MVP HME operational platform first; subsequent point releases layer on. The Sprint Plan owns the sprint-by-sprint allocation; this URS describes the end-state requirements regardless of which release lands them. See `ArcConnect_Portal_Sprint_Plan.md` for sprint cards and `ArcConnect_Portal_URS_Sprint_Crossreference.md` for the master REQ → Sprint mapping.

### 4.1 Release train

| Release | Sprints | Calendar | Headline capability |
|---|---|---|---|
| **Release 1** | S1 – S21 | ~10 months | MVP HME operational platform — auth, org/user mgmt, BAA via upload-as-PDF, patients, clinical records, devices via mobile barcode scan, sessions, adherence, alerts, tasks, reports, ABMRC oversight, hardening, V&V, UAT, launch |
| **Release 1.1** | S22 – S24 | ~6 weeks | E-signature path — BAA send-for-e-sig, patient consent send-for-e-sig, envelope status dashboard, email-from-portal, signature audit, reminder + cancellation. LD-6 fully satisfied |
| **Release 1.2** | S25 – S28 | ~8 weeks | Patient engagement (E12) + referral network (E13) — two-way messaging, mood, surveys, unified inbox, engagement toggles, patient goals, mobile feature-gating, referring clinics + providers + history + productivity |
| **Release 1.3** | S29 – S30 | ~4 weeks | Analytics suite (E14) — geographic + lung-view heat map, network rollup, drill-down, ABMRC state map, cross-patient comparison, adherence comparison, firmware fleet view |
| **Release 2** | future | — | Major next — granular RBAC, multi-locale UI, GDPR user-facing workflows, per-tenant theming, bulk patient CSV import, device telemetry ingestion, survey customization, Inbox SLA alerts |

### 4.2 Internal waves (Release 1)

Inside Release 1, work is organized into 7 waves so each wave produces a deployable demoable increment. Epics E19 (Document Signing — upload paths only in Release 1) and E20 (Privacy & Localization Forward-Compatibility) are cross-cutting: their requirements interleave with several waves rather than living in a single wave column.

| Wave | Epics | Outcome |
|---|---|---|
| **W1 — Platform** | E1 Platform Foundations · E2 Authentication & Session · E20 (data-subject IDs, locale fields, i18n scaffolding) | A user can be issued credentials and sign in. Logging, authorization scaffolding, schema migration discipline, deploy pipeline, and the GDPR/i18n architectural primitives are in place. |
| **W2 — Tenant onboarding** | E3 Organization Management & BAA · E4 User Management · E19 (REQ-19.4 BAA upload path) · E20 (consent record store, residency field) | ABMRC can onboard a customer with an uploaded BAA, invite a group admin; the customer can add satellite locations and users. |
| **W3 — Clinical data foundations** | E5 Patient Records · E6 Clinical Records (Rx/insurance/history) · E7 Device Fleet · E8 Therapy Session Pipeline · E19 (REQ-19.6 consent upload path) | Patients (referrer-optional), devices via mobile barcode scan, prescriptions captured; device assignment via uploaded consent; sessions ingest from device gateway. |
| **W4 — Active monitoring** | E9 Adherence · E10 Alerts · E11 Tasks | Adherence is computed nightly, configurable rules generate alerts, alerts can be triaged into tasks. |
| **W5 — Reporting & oversight** | E15 Reporting & Compliance · E16 ABMRC Console · E17 Notifications · E14 (REQ-14.6 snapshot store in shadow mode) | Therapy summary report, ABMRC drill-in with justification, reciprocal audit, org audit log, notifications (email + SMS) live, heat-map snapshot store accumulates data for Release 1.3. |
| **W6 — Privacy + Security controls** | E20 (right-of-access query helper, erasure cascade plan, RTL CSS) · E18 (CVE scanning) · E21 (security control implementation) | GDPR helpers ship as tested library code; cybersecurity controls implemented and traced; CVE pipeline live. |
| **W7 — Hardening & compliance** | E18 Operational Readiness · E21 Cyber Risk Doc + signing · V&V · UAT · GA | Observability, retention, RSS, backup, perf, pen test, browser, a11y, cybersecurity Risk Assessment + Control Document signed, Usability File signed, V&V signed, UAT acceptance signed, **Release 1 GA at S21**. |

Release 1.1 / 1.2 / 1.3 each ship abbreviated UAT against their delta features only. The Release 1 V&V report stays valid for the platform; no re-execution required unless a point release modifies a Release 1 Must requirement.

---

## 5. Epic & requirement catalog

### Epic E1: Platform Foundations

**Cross-reference stub.** Requirements for this epic are canonical in the **NFR** (4 reqs: REQ-1.1, REQ-1.2, REQ-1.5, REQ-1.6) and **SAC** (2 reqs: REQ-1.3, REQ-1.4) companion documents. The Appendix A inventory in §8 lists each REQ with its Source Doc.

---

### Epic E2: Login & Authentication

**Mission:** Enable Arc Connect users to log in quickly and securely using verified, **passwordless** authentication methods. The login experience minimizes friction (no passwords to remember, no password-reset rituals) while maintaining compliance with healthcare security standards. The same auth model serves all Arc Connect users uniformly: patients on the mobile app, HME staff using the portal, and ABMRC super-admin operators.

Users sign in with **one-time passcode (OTP) delivered to email or mobile**, or via **supported social SSO (Google, Apple)**. After a successful first sign-in, users may optionally enable **biometric authentication** (Face ID, Touch ID, Android biometric) for subsequent sessions. Session tokens are persisted securely between app launches; logout clears session and cached PHI.

Per LD-8 the role model stays minimal (super_admin / admin / user). Per the prior REQ-2.7 decision the entire authentication core — OTP issuance, SSO callback handling, session-token issuance, biometric adapter — is implemented as a **shared library used by both the mobile app and the portal** (see SAC REQ-2.7). Platform-specific adapters wrap the shared core: native Keystore / Secure Enclave on mobile; HttpOnly secure cookies + WebAuthn for biometric on supported browsers in the portal.

**Reference standards:** HIPAA Security Rule (45 CFR §164.312); GDPR Articles 5 and 32; NIST 800-63B for OTP and biometric authentication assurance.

#### REQ-2.1 — Sign-in via one-time passcode (Email or Mobile)
**Story:** As an Arc Connect user, I need to sign in with my email or mobile number using a one-time passcode delivered to that channel so that I can access the platform without managing a password.

**Acceptance criteria:**
1. The sign-in screen accepts either an email address or a mobile number (E.164) as the user identifier.
2. On submission the system delivers a numeric OTP (6 digits) to the chosen channel within 30 seconds; the OTP is valid for 5 minutes and is single-use.
3. The user enters the OTP on the next screen; on match, the system establishes a session.
4. The user can request a fresh OTP at most once every 60 seconds; subsequent requests within the cooldown show a patient-friendly countdown ("You can request a new code in 47 seconds").
5. After 5 invalid OTP entries within the OTP's 5-minute validity window, the OTP is invalidated and the user must request a fresh code; this protects against guessing without indefinitely locking the user out.
6. Error messages are patient-friendly and actionable (e.g., "That code didn't match. Please check the code or request a new one.") and never reveal whether the email/mobile is registered (to prevent account enumeration).
7. Successful sign-in is recorded in the audit log; failed OTP entries are recorded with attempt count and source IP but without the entered value.

**Priority:** Must · **Effort:** M · **Depends on:** REQ-2.7, REQ-17.1, REQ-17.2

#### REQ-2.2 — Sign-in via Google or Apple SSO
**Story:** As an Arc Connect user, I need to sign in with my existing Google or Apple identity so that I can use the platform without creating new credentials.

**Acceptance criteria:**
1. The sign-in screen exposes "Continue with Google" and "Continue with Apple" buttons alongside the OTP option.
2. SSO uses standard OAuth 2.0 / OpenID Connect flows; the system requests only `openid`, `email`, and `name` scopes (minimum necessary).
3. On successful SSO callback, the system establishes a session and creates a unified user profile per REQ-2.6 if one does not exist.
4. SSO providers in Release 1 are limited to **Google** and **Apple**; Facebook is explicitly excluded for users with PHI access.
5. SSO users do not require an OTP step on sign-in (the SSO provider's own MFA, when configured by the user, is honored upstream).
6. SSO callback errors render patient-friendly messages and a retry path; the system never exposes provider-side internals.

**Priority:** Must · **Effort:** M · **Depends on:** REQ-2.7

#### REQ-2.3 — First-time-user account creation upon invitation acceptance
**Story:** As a newly-invited portal user (or admin-provisioned ABMRC operator), I need to accept my invitation by verifying my email or mobile via OTP or SSO so that an account is created and bound to my role without my having to set a password.

**Acceptance criteria:**
1. Invitation tokens (REQ-4.1) are single-use, expire at the stored timestamp, and bind the invitee's email + admin/user flag + (for ABMRC invitations) super_admin flag.
2. The acceptance flow asks the invitee to verify the invited email or mobile via OTP, OR to sign in with Google / Apple SSO using the same email.
3. On successful verification, the system creates the user record with the role pre-set on the invitation, marks the invitation accepted, and writes an audit-log event.
4. The acceptance flow includes mandatory acknowledgment of the Terms of Use and Privacy Policy before the account is finalized; the acknowledgment timestamp is recorded.
5. If the invitee tries to verify via a different email/mobile than the one invited, the flow is blocked with a clear message ("This invitation was sent to a different address; please use the address on the invitation").

**Priority:** Must · **Effort:** M · **Depends on:** REQ-2.1, REQ-2.2, REQ-4.1

#### REQ-2.4 — Session management with persistence, revocation, and forced logout
**Story:** As an Arc Connect user, I need my session to persist across app launches and to be cleared on logout so that I have continuous access during use and reliable security after use.

**Acceptance criteria:**
1. Session tokens persist between app launches for a defined period (default: 30 days of inactivity for mobile; 12 hours of inactivity for portal browser; both configurable per organization within ABM-defined limits).
2. The user can log out at any time; logout invalidates the session token server-side, clears the cached session client-side, and purges any cached PHI from local storage / IndexedDB / app keystore.
3. The portal profile page (and the mobile app settings) lists active sessions with device fingerprint summary, last-active timestamp, and city-level geolocation; the user can revoke any individual session or "sign out everywhere".
4. The system supports **forced logout on remote session invalidation**: when an admin deactivates a user (REQ-4.3) or a security event triggers (per CSR REQ-21.8), the next request from that session is rejected and the client clears local state.
5. Tokens are stored using the platform's secure-storage primitive: Android Keystore on Android, iOS Secure Enclave on iOS, HttpOnly + Secure + SameSite=Strict cookies on the portal browser. No token is written to plain-text local storage or application logs.
6. Session timeout, persistence, and revocation behavior is consistent across mobile and portal because both consume the shared auth core (REQ-2.7).

**Priority:** Must · **Effort:** M · **Depends on:** REQ-2.7

#### REQ-2.5 — Biometric authentication for return sessions
**Story:** As a returning Arc Connect user, I need to enable biometric authentication (Face ID, Touch ID, fingerprint) so that subsequent sign-ins are quick and friction-free.

**Acceptance criteria:**
1. After a successful first sign-in (via OTP or SSO), the user is offered an opt-in to enable biometric authentication.
2. On supported devices the system uses the platform-native biometric API: Face ID / Touch ID on iOS, BiometricPrompt on Android, WebAuthn (`navigator.credentials.get`) on portal browsers that expose platform authenticators.
3. Biometric-enabled subsequent sign-ins do not require OTP or SSO callback; the biometric proves possession of the device and the device proves prior verification.
4. The user can disable biometric at any time from settings; disabling clears the local biometric binding without invalidating the active session.
5. Biometric setup gracefully handles device incompatibility, OS-level biometric disable, and permission denial: in any of these cases the system falls back to OTP or SSO sign-in without error.
6. Biometric data itself never leaves the device; the system only ever sees the platform authenticator's signed assertion.

**Priority:** Should · **Effort:** M · **Depends on:** REQ-2.1, REQ-2.2, REQ-2.7

#### REQ-2.6 — Unified user profile across authentication methods
**Story:** As an Arc Connect user, I need a single account regardless of whether I sign in by email OTP, mobile OTP, Google, or Apple, so that my history and PHI are not split across multiple profiles.

**Acceptance criteria:**
1. On first sign-in via any method, if an existing account matches the email (case-insensitive) or the mobile (E.164), the system **links** the new sign-in method to the existing account rather than creating a duplicate.
2. The unified profile stores: name, email (verified at first OTP / SSO use), mobile (verified at first OTP use), region (per SAC REQ-20.4 data residency), consent flags (Terms of Use + Privacy Policy with timestamps), and the set of authentication methods the user has linked.
3. The user can manage their linked authentication methods (add a new sign-in method, remove an existing one) from profile settings, with at least one method always required.
4. Where the email associated with a Google or Apple SSO does not match any existing account email, the system creates a new account; if the user later wants to merge accounts, the merge is an explicit admin-mediated operation (out of Release 1 scope; flag as Release 1.1 backlog).
5. Account linkage is auditable: every link / unlink writes an audit-log event with timestamp, actor, and the methods involved.

**Priority:** Must · **Effort:** M · **Depends on:** REQ-2.1, REQ-2.2


---

### Epic E3: Organization Management & BAA Lifecycle

**Mission:** ABMRC's customer onboarding workflow plus the BAA lifecycle that gates ABMRC's view-only access.

#### REQ-3.1 — Multi-tenant data isolation
**Story:** As a customer, I need an absolute guarantee that another customer cannot read or mutate my data so that the multi-tenant platform is safe to share.

**Acceptance criteria:**
1. Every clinical-data query filters by `organization_id` (or, for group admins, the main org's set of satellite location IDs).
2. Cross-tenant ID guesses (URL or API) return 404 or 403; never another tenant's data.
3. Failed cross-tenant access attempts are written to the audit log.
4. Penetration test (REQ-18.4) verifies isolation across the full role × route matrix.

**Priority:** Must · **Effort:** L · **Depends on:** REQ-1.3, REQ-1.4

#### REQ-3.2 — Create new customer organization (ABMRC)
**Story:** As an ABMRC operator, I need to create a new customer main organization with NPI and contact metadata so that onboarding can begin.

**Acceptance criteria:**
1. ABMRC operator submits: name, NPI, address, primary contact, signed BAA PDF. The form is reachable two ways: (a) **directly** from the ABMRC console, or (b) **prefilled** by approving a self-service signup request per REQ-3.9 — in path (b) the operator only needs to attach the signed BAA PDF.
2. Organization is created with `status=pending_setup`.
3. NPI is validated against NPPES; failure is non-blocking but logged with a warning surfaced in the ABMRC dashboard.
4. An initial group-admin invitation is generated automatically and emailed to the address on file. In path (b) the default invitation address is the submitter's email; the ABMRC operator can override the invitation email and name on the approve form before final submission (see REQ-3.9 AC-10) — common case: the submitter was a sales or IT contact, but the operational admin is someone else.

**Priority:** Must · **Effort:** M · **Depends on:** REQ-2.3, REQ-3.3

#### REQ-3.3 — BAA storage and lifecycle
**Story:** As an ABMRC operator, I need to capture and store every customer's signed BAA with a clear active/superseded/terminated status so that ABMRC operators are blocked from PHI access when no active BAA is on file, and so that a full audit history is preserved across BAA replacements and contract terminations.

**Acceptance criteria:**
1. The BAA record captures: `signed_date`, `effective_from`, signer name and title, `source` (`e_signature` or `uploaded_pdf`), `status` (`active`, `superseded`, `terminated`), file path to the signed PDF, and original filename. **BAAs do not have an expiration date** — a BAA remains in force from `effective_from` until it is replaced (status → `superseded` when a newer BAA supersedes it) or the underlying business relationship ends (status → `terminated`).
2. ABMRC drill-in to a customer is blocked when no `active` BAA is on file; a banner explains why and points to the BAA upload / e-sig action.
3. **A customer organization has at most one `active` BAA at any time.** Uploading or e-signing a new BAA for a customer that already has an active BAA atomically marks the prior BAA `superseded` and the new BAA `active`. A `terminate` action (BAA-revocation flow per REQ-3.4) sets the active BAA to `terminated` and leaves the customer with no active BAA.
4. Every status transition writes an audit-log event (REQ-15.2) capturing actor, prior status, new status, timestamp, and free-text reason.
5. All BAA records are retained indefinitely regardless of status — the system does not delete BAA records, even on customer organization revocation. Access-gating logic reads from the most recent `active` record.
6. BAA files are encrypted at rest using the strategy chosen in the Release 1.1 open question (AES-GCM per-tenant or HSM-backed).
7. Both source paths (e-signature per Epic E19, or upload-as-PDF per REQ-19.4) write into the same record schema; downstream logic treats them identically.

**Priority:** Must · **Effort:** L · **Depends on:** REQ-1.1, REQ-19.3, REQ-19.4

#### REQ-3.4 — Suspend, activate, and revoke organizations
**Story:** As an ABMRC operator, I need to suspend a customer organization without deleting their data so that I can pause access during contract disputes or BAA gaps.

**Acceptance criteria:**
1. Operator actions: Activate, Suspend, Revoke BAA. Each requires a structured reason (BAA terminated / unpaid invoice / contract dispute / other + free text). The Revoke-BAA action sets the customer's active BAA to `terminated` per REQ-3.3.
2. Suspended organizations: all customer logins blocked with a clear message; data is preserved.
3. Revoked BAA: ABMRC drill-in is blocked; the customer's portal continues working.
4. Status changes write an audit-log event with actor, target, reason.

**Priority:** Must · **Effort:** S · **Depends on:** REQ-3.3, REQ-1.4

#### REQ-3.5 — Provision satellite locations under a main organization
**Story:** As a group admin, I need to add a new satellite location so that I can roll out the platform to a new branch.

**Acceptance criteria:**
1. The group admin submits: name, address, phone, timezone (validated against the IANA timezone database).
2. The new satellite is auto-linked to the main organization.
3. The group admin may invite a satellite-location admin inline.
4. The new satellite is immediately visible in the location switcher and the network rollup view.

**Priority:** Must · **Effort:** S · **Depends on:** REQ-3.2, REQ-4.1

#### REQ-3.6 — Edit organization settings
**Story:** As a group admin or satellite-location admin, I need to edit my organization's contact information, address, timezone, and logo so that displayed metadata stays current.

**Acceptance criteria:**
1. Editable fields: name, phone, email, full address, timezone, logo (PNG/JPG/GIF/SVG ≤ 2 MB).
2. Group admins edit their main organization and any satellite under it; satellite admins edit their own satellite.
3. Logo uploads are stored encrypted and served over HTTPS.

**Priority:** Must · **Effort:** S · **Depends on:** REQ-3.5

#### REQ-3.7 — Default assignee for inbound engagement
**Story:** As a satellite-location admin, I need to designate a default user to receive new patient messages and mood notes so that nothing falls into an empty queue.

**Acceptance criteria:**
1. Settings page exposes a default-assignee dropdown sourced from active users at the satellite.
2. New inbox items inherit the default assignee unless overridden.
3. Changing the default does not retroactively reassign existing items.

**Priority:** Should · **Effort:** S · **Depends on:** REQ-3.6, REQ-12.4

#### REQ-3.8 — Public self-service signup form
**Story:** As an HME or home-health organization, I need to request an Arc Connect Provider Portal account on my own through a public form on the Arc Connect website so that I do not have to wait for ABMRC to initiate my onboarding manually.

**Acceptance criteria:**
1. The Arc Connect public website exposes a "Get started" / "Sign up" call-to-action that opens a public, **unauthenticated** signup form. The form is reachable without any prior account.
2. The form collects: organization NPI (10-digit National Provider Identifier; client-side format validation), organization legal name, organization address (street, city, state, ZIP), submitter's full name, and submitter's email address. All fields are required.
3. The form rate-limits by source IP (no more than 3 submissions per IP per hour) and includes a server-side honeypot field to deter automated submissions. Both protections are enforced server-side; client-side checks alone are not sufficient.
4. On successful submission, the system creates a `signup_request` record with `status='pending_review'`, captures the submission timestamp and source IP for audit, and shows a confirmation page to the submitter ("Your request is under review; an ABMRC representative will contact you within 2 business days at the email you provided").
5. The system dispatches an email notification to the configured ABMRC operations distribution list with the submitted contents and a deep link to the signup-review queue (REQ-3.9). Until the transactional-email pipeline is live (REQ-17.1), the notification is queued to a no-op stub; the in-portal review queue is the authoritative surface either way.
6. **Submissions never auto-create a customer organization** — every signup request requires explicit ABMRC approval per REQ-3.9. The form does not collect commercial terms, payment information, or BAA signatures.
7. **CAPTCHA on the public form.** The signup form presents a privacy-preserving CAPTCHA challenge (per CSR REQ-21.9) and the server rejects submissions whose CAPTCHA token is missing or fails verification, returning HTTP 400 without creating a record. The honeypot (AC-3) and rate limiter remain in place as defense in depth — CAPTCHA is the primary anti-bot control, the others are backstops.
8. **ABMRC notification email template.** When the transactional-email pipeline is live, the ABMRC notification email shall include (a) subject "[Arc Connect] New signup request — {org_name}", (b) submitted organization name, NPI, full address, submitter name + email, submission timestamp, source IP, and (c) a deep link to the signup-review detail screen for that request. The email shall be plain-text or single-template HTML with a known sender address (`signups@abmrc.com` or equivalent).
9. **Marketing-site integration.** The signup form is delivered through the public Arc Connect marketing website. SAC REQ-3.8a defines the API contract that lets the marketing site post signup submissions to the portal without iframing the portal-hosted form.

**Priority:** Must · **Effort:** S · **Depends on:** REQ-1.1, REQ-1.4, REQ-3.9, REQ-17.1, CSR REQ-21.9, SAC REQ-3.8a

#### REQ-3.9 — Signup request review and approval (ABMRC)
**Story:** As an ABMRC operator, I need a review queue that surfaces every pending self-service signup request so that I can approve, reject, or request more information from the submitter, and so that an approved signup auto-creates the customer main organization without re-keying the data.

**Acceptance criteria:**
1. The ABMRC console exposes a **Pending signups** section listing every signup request whose status is `pending_review` or `info_requested`, showing: submission timestamp, organization name, NPI, submitter name and email, source IP, status, and an action button.
2. The review screen for a single request displays all submitted fields and offers three actions:
   - **Approve** — creates a customer main organization per REQ-3.2 with the submitted fields prefilled (operator only needs to attach the signed BAA PDF); sends a templated email to the submitter with next-step instructions; sets the signup request status to `approved` and stores the resulting `organization_id`.
   - **Reject** — requires a structured reason category from {missing or invalid NPI · existing customer organization · suspicious source · commercial terms not aligned · other} plus optional free-text notes; sends a templated email to the submitter with the reason category; sets the signup request status to `rejected`.
   - **Request more info** — requires a free-text message; emails the submitter with the message; sets the signup request status to `info_requested`. The submitter can reply by email; ABMRC operators manually transition the request back to `pending_review` once the response is received.
3. The ABMRC dashboard (REQ-16.1) displays a count badge of pending signup requests so operators see new inbound requests without navigating away from their primary view.
4. Every status transition writes an audit-log event (REQ-15.2) capturing actor, prior status, new status, timestamp, and reason / message text where applicable.
5. Signup requests are retained indefinitely regardless of final status — `approved`, `rejected`, and abandoned `info_requested` records are not deleted.
6. Status transitions follow this state machine: `pending_review` → `info_requested` (optional, may return to `pending_review`) → `approved` or `rejected`. Approval is final (an `approved` request cannot be re-rejected); rejection is final (a `rejected` request cannot be reopened, but the submitter may submit a fresh request).
7. **Templated submitter emails.** Each terminal action sends a templated email to the submitter via the transactional-email pipeline (REQ-17.1):
   - **Approve email** — subject "[Arc Connect] Your signup request was approved · {org_name}". Body confirms the organization is created in `pending_setup` and gives the next step (BAA execution and contact from ABMRC operations within 1 business day).
   - **Reject email** — subject "[Arc Connect] Update on your signup request · {org_name}". Body states the request was not approved and includes the reason category (free-text rejection notes are NOT included in the email — they remain on the audit record only).
   - **Request-more-info email** — subject "[Arc Connect] Quick question about your signup · {org_name}". Body contains the operator's free-text message and a "reply to this email to respond" instruction.
   - All three templates use the same sender address as REQ-3.8 AC-8 and the same single-template HTML / plain-text format.
8. **Audience-specific terminology.** The product deliberately uses two distinct user-facing terms for the same underlying entity:
   - The **public-facing form** (REQ-3.8) carries "Sign up your organization" branding because the prospective HME is being onboarded to the platform.
   - The **ABMRC operator-facing surfaces** (this REQ-3.9: review queue, request detail page, dashboard count badge in REQ-16.1) refer to the same entity as **"Pending Requests"** / **"request"** because, from the operator's perspective, they are reviewing inbound *requests*, not browsing a feed of completed signups.
   Internal identifiers (the `signup_requests` database table, route paths like `/super/signups`, audit-log event types) keep "signup" wording as code-level jargon — the rename is user-facing-copy only. New screens added to either surface in future releases shall conform to the audience-appropriate term.
9. **All-time totals on operator surfaces.** Aggregate count tiles or badges on operator-facing surfaces (the queue page's status strip, the dashboard's pending-count badge in REQ-16.1) shall reflect **all-time totals** across the lifetime of the system for each status. Implementation must not derive these counts from a windowed list (e.g., "last 25 closed") because that capping silently breaks once the queue grows. The "Recently closed" list itself remains capped at 25 rows for scannability, but the tile counts are independent of that list.
10. **Operator-editable group-admin invite on approval.** The Approve action on the request detail screen presents three editable fields — group-admin email, first name, last name — prefilled with the submitter's information from the signup request:
    - Defaults: `invite_email` = `signup_request.submitter_email`; `invite_first_name` and `invite_last_name` are derived from `signup_request.submitter_name` (split on first whitespace).
    - The ABMRC operator may override any of the three fields before clicking Approve. Required-field validation: `invite_email` must be a valid email format; first and last name must be non-empty. Validation failure returns the operator to the detail screen with a flash error and no state change.
    - On successful Approve, the invitation is created against the operator-final values (not the original submitter values). The first invitation accepted on a parent organization with `parent_id IS NULL` and `role='admin'` is the group admin per the URS §2.3 role glossary.
    - Any override of the email field (i.e., `invite_email != submitter_email`) is recorded in the audit-log transition note (per AC-4) so the override is discoverable later.
    - Rationale: the submitter is often a sales contact, IT person, or office manager who initiated the inquiry but is not the right operational owner of the portal. Forcing the invite to go to the submitter would create friction and a wrong-recipient email; allowing the operator to override at approve-time is the cheapest way to land the invite on the right person.

**Priority:** Must · **Effort:** M · **Depends on:** REQ-3.2, REQ-3.8, REQ-15.2, REQ-16.1, REQ-17.1

---

### Epic E4: User Management

**Mission:** Invite, profile, role assignment, and notification preferences for portal users.

#### REQ-4.1 — Invite a new user (admin scope)
**Story:** As a group admin or satellite-location admin, I need to invite a colleague so that they can join my organization's portal.

**Acceptance criteria:**
1. Admin submits: first name, last name, email, and admin/user toggle (per LD-8 the role enum is binary at the customer tier — admin or user).
2. The invitation is single-use, expires after 7 days, and triggers an email with the acceptance link.
3. Admins can resend or revoke pending invitations.
4. Group admins can invite to any satellite under their main organization; satellite admins can invite only to their own satellite.

**Priority:** Must · **Effort:** S · **Depends on:** REQ-2.3, REQ-17.1

#### REQ-4.2 — Edit user profile and admin toggle
**Story:** As an admin, I need to edit a colleague's profile and toggle them between admin and user so that organizational changes are reflected in the portal.

**Acceptance criteria:**
1. Editable fields: first name, last name, phone, admin/user toggle.
2. A user cannot demote themselves below admin if they are the last admin of an organization.
3. Admin/user changes write an audit-log event with old and new values.

**Priority:** Must · **Effort:** S · **Depends on:** REQ-4.1

#### REQ-4.3 — Deactivate and reactivate users
**Story:** As an admin, I need to deactivate a user who has left so that they can no longer sign in, while keeping their historical activity intact.

**Acceptance criteria:**
1. Deactivation flips an `is_active` flag; the user can no longer authenticate.
2. Historical records (alerts they acknowledged, tasks they completed) retain the user reference.
3. Deactivation does not remove the user from the database; reactivation restores access without re-invitation.

**Priority:** Must · **Effort:** S · **Depends on:** REQ-4.1

#### REQ-4.4 — Per-user notification channel preference
**Story:** As a clinician, I need to choose where I am notified so that I am not blasted on every channel for every alert.

**Acceptance criteria:**
1. Profile page exposes channel selection: email · SMS · both · none.
2. SMS-target phone (E.164) is captured separately from contact phone.
3. Each notification dispatch respects the user's channel and the alert rule's recipient roles.

**Priority:** Must · **Effort:** S · **Depends on:** REQ-4.2, REQ-17.1, REQ-17.2

#### REQ-4.5 — RSS / news feed widget configuration
**Story:** As a user, I need to choose which news feeds appear in the portal's bottom-right widget so that I can follow industry news (respiratory care updates, regulatory news, vendor announcements) without leaving my workflow.

**Acceptance criteria:**
1. Profile page exposes a feed selector (curated catalog by category: industry news, weather, sports, lifestyle).
2. Default selections vary by role; users may override.
3. Feed widget shows the latest items from selected feeds, refreshes on click.
4. Feed items render as clickable links opening in a new tab; widget collapses to a small icon when minimized.
5. The curated catalog is editable by ABMRC operators (add / remove / re-categorize feeds) without a code deploy.

**Priority:** Should · **Effort:** S · **Depends on:** REQ-4.2

---

### Epic E5: Patient Records

**Mission:** Patient demographics, lifecycle status, mobile-app pairing display, and inter-satellite transfers.

#### REQ-5.1 — Create a new patient record
**Story:** As a satellite-location admin or clinician, I need to enter a new patient by hand so that I can onboard a referral that is not in any feed.

**Acceptance criteria:**
1. Form captures: MRN, first/last name, DOB, phone, email, full address, preferred language, diagnosis, referring clinic and provider.
2. MRN is unique within the satellite; collisions are blocked with a clear message.
3. The patient is created with `status=active`.
4. On save, the system writes a `patient_referral_history` row anchoring the referring clinic and provider.

**Priority:** Must · **Effort:** S · **Depends on:** REQ-3.5, REQ-13.1, REQ-13.2

#### REQ-5.2 — Edit patient demographics
**Story:** As a satellite-location admin, I need to edit a patient's demographics so that records stay accurate as patients move or update contact info.

**Acceptance criteria:**
1. All demographic fields from REQ-5.1 are editable except MRN.
2. Edits write an audit-log event with old/new values for sensitive fields (address, phone).

**Priority:** Must · **Effort:** S · **Depends on:** REQ-5.1

#### REQ-5.3 — Transfer patient between satellites
**Story:** As a group admin, I need to transfer a patient to a different satellite under the same main organization so that I can re-route a snowbird patient or a relocated case.

**Acceptance criteria:**
1. Group admin selects a target satellite from the main organization's location list.
2. A confirmation modal explains the cascade: device assignments follow the patient; open alerts and tasks transfer; inbox items transfer.
3. The transfer writes an audit-log event with old and new organization IDs.

**Priority:** Should · **Effort:** M · **Depends on:** REQ-5.2

#### REQ-5.4 — Display mobile-app pairing status
**Story:** As a clinician, I need to see whether a patient's mobile app is paired and recently synced so that I know if my message will be delivered.

**Acceptance criteria:**
1. Patient detail header displays: "Mobile app: paired (last sync N hours ago)" or "Not paired".
2. When unpaired, the inbox and messaging UI shows a non-blocking warning.
3. The pairing flag is read-only in Release 1 per LD-4.

**Priority:** Must · **Effort:** S · **Depends on:** REQ-5.1

#### REQ-5.5 — Mark patient discharged or inactive
**Story:** As a clinician, I need to mark a patient as inactive when they are discharged, deceased, transferred out, or lost to follow-up so that they stop appearing in active rolls.

**Acceptance criteria:**
1. Status toggle requires a structured reason (discharged · deceased · transferred · lost-to-follow-up).
2. Inactive patients are hidden from default lists but visible via filter.
3. All open alerts auto-resolve with reason "patient inactive".
4. Assigned devices are auto-marked for return.

**Priority:** Must · **Effort:** M · **Depends on:** REQ-5.2, REQ-7.3, REQ-10.4

#### REQ-5.6 — Patients list with filtering and sort
**Story:** As any clinical user, I need a paginated, filterable patient list so that I can find patients quickly.

**Acceptance criteria:**
1. List shows: name, MRN, status, modality (Cough/Clear), 30-day adherence chip per modality, last session timestamp, alert count.
2. Filters: status, modality, adherence band, alert presence, referring clinic.
3. Sort by any column; sort state persists across page navigation in the user's session.
4. Group admins see all satellites; satellite users see their own satellite's patients.

**Priority:** Must · **Effort:** M · **Depends on:** REQ-5.1, REQ-9.1

---

### Epic E6: Patient Clinical Records

**Mission:** Prescriptions per modality, insurance with per-modality auth tracking, and longitudinal clinical history.

#### REQ-6.1 — Manage prescription per modality
**Story:** As a clinician, I need to record the BiWaze Cough and BiWaze Clear prescriptions separately so that device settings and adherence calculations match what was prescribed.

**Acceptance criteria:**
1. One active prescription per patient × modality; previous prescriptions retained as inactive.
2. Cough fields: cycles, inspiratory pressure (cm H₂O), inspiratory time (s), expiratory pressure, expiratory time, pause pressure, pause time. Range validation per device specs.
3. Clear fields: PEP pressure, PEP time, oscillation pressure, oscillation time, nebulizer enabled, nebulizer medication, oxygen-bleed flag, oxygen flow.
4. Optional Rx PDF upload, stored encrypted with original filename retained.

**Priority:** Must · **Effort:** M · **Depends on:** REQ-5.1, REQ-13.2

#### REQ-6.2 — Manage patient insurance coverage
**Story:** As a billing analyst, I need to record primary, secondary, and tertiary insurance coverage with per-modality authorization tracking so that I can pursue prior authorization on each device.

**Acceptance criteria:**
1. One row per coverage_type per patient: payer name, plan type, member ID, group number, effective date, next review date.
2. Per-modality fields: cough approval date and auth number; clear approval date and auth number.
3. Inactive coverage is retained as `is_active=0`.

**Priority:** Must · **Effort:** S · **Depends on:** REQ-5.1

#### REQ-6.4 — Patient clinical history (vitals, hospitalizations, oxygen)
**Story:** As a clinician, I need to record observations over time so that I can correlate device data with clinical trajectory.

**Acceptance criteria:**
1. Each observation captures: date, SpO₂ %, FEV1 (L and % predicted), FVC (L and % predicted), oxygen status (continuous · nocturnal · PRN · exertion), hospital admission date, hospital discharge date, admission reason, free-text notes.
2. Patient detail header pins the most recent values.
3. Trended chart of SpO₂ and FEV1 over the last 12 months is displayed on the patient detail page.

**Priority:** Should · **Effort:** M · **Depends on:** REQ-5.1

---

### Epic E7: Device Fleet Management

**Mission:** Device intake (mobile barcode-scan only — no manual portal entry), assignment with consent, returns, retirement, firmware tracking, telemetry SLA. The mobile app is also the only Arc Connect surface HME staff use in the field; their mobile experience is intentionally restricted to the Link-Device function.

#### REQ-7.1 — Add a device to the fleet via mobile barcode scan
**Story:** As an HME staff member in the field, I need to scan the manufacturer barcode on a BiWaze Cough or BiWaze Clear unit using the Arc Connect mobile app so that the device is automatically registered to my organization with the correct serial number — without anyone re-keying it into the portal.

**Acceptance criteria:**
1. The Arc Connect mobile app exposes a **"Link a device"** screen for authenticated HME-role users (see REQ-7.6) that opens the device camera and scans the manufacturer-applied barcode/QR on a BiWaze Cough or BiWaze Clear chassis.
2. A successful scan extracts the device serial and model identifier (Cough vs. Clear) from the encoded payload. If the code is unreadable or does not match the expected BiWaze format, the app shows a clear retry message; no partial record is created.
3. On confirmation the mobile app posts `{serial, model, scanned_at, scanned_by_user_id, scanning_org_id}` to the portal device-intake endpoint and the portal creates a device record with: serial, model, registered-at timestamp, scanning user, scanning organization, and `status='unassigned'`.
4. **Manual serial-number entry is not available in the portal.** The portal contains no "Add device" form; the mobile barcode scan is the **only** path by which a device is added to the fleet (see LD-9).
5. Serial uniqueness is enforced platform-wide. Re-scanning a device that already exists is idempotent: the app surfaces the existing record (and its current status / assignment) and does not create a duplicate.
6. The newly added device appears immediately in the satellite-location's device fleet view with `status='unassigned'`. From there it can be assigned to a patient via REQ-7.2.
7. A device added by mistake is removed from active inventory via REQ-7.3 (retire). Hard-delete is intentionally not provided so that fleet audit history is preserved.

**Priority:** Must · **Effort:** M · **Depends on:** REQ-2.1, REQ-3.5, REQ-7.6

#### REQ-7.2 — Assign a device to a patient (with consent form)
**Story:** As a clinician, I need to attach a signed patient-consent form when I assign a device so that compliance is satisfied, and I need to choose between sending the consent for e-signature or uploading a pre-signed PDF.

**Acceptance criteria:**
1. Assignment form requires: patient, device, assigned date, and one of the following consent paths:
   - **E-signature path:** initiate the consent envelope via Epic E19; the assignment is provisional (`pending_consent`) until the patient signs.
   - **Upload path:** upload a signed consent file (PDF/JPG/PNG ≤ 10 MB).
2. Device status auto-flips to `in_use` once a signed consent is on file (immediately for upload; on signature event for e-sig).
3. Consent file is stored encrypted with the original filename retained; the consent record references the signed document regardless of source.
4. The clinician can switch path mid-flow if the patient is unable to e-sign (e.g., switch to upload after a paper-signed visit).

**Priority:** Must · **Effort:** S · **Depends on:** REQ-7.1, REQ-5.1, REQ-19.5, REQ-19.6

#### REQ-7.3 — Return or retire a device
**Story:** As a satellite-location admin, I need to mark a device as returned or retired so that I can re-issue it or remove it from active inventory.

**Acceptance criteria:**
1. "Return" sets the assignment's returned date and flips the device to `in_stock`.
2. "Retire" flips the device to `retired` and removes it from default fleet views.
3. Optional decontamination-logged checkbox on return.

**Priority:** Must · **Effort:** S · **Depends on:** REQ-7.2

#### REQ-7.4 — Device telemetry "last contacted" view
**Story:** As a satellite-location admin, I need to see which devices have not phoned home in N days so that I can troubleshoot connectivity proactively.

**Acceptance criteria:**
1. Devices list displays the most recent telemetry timestamp; sortable.
2. A canned filter: "Not seen in 7 days".
3. The system supports an alert rule on the metric `device_offline_hours` (see REQ-10.2).

**Priority:** Should · **Effort:** S · **Depends on:** REQ-7.1, REQ-8.1

#### REQ-7.5 — Firmware version distribution view (ABMRC)
**Story:** As an ABMRC operator, I need to see firmware version distribution across the deployed fleet so that I can plan rollout campaigns.

**Acceptance criteria:**
1. ABMRC console shows a histogram by firmware version, filterable by model and customer organization.
2. Per-device update status is computed: current · behind by N versions · unknown.

**Priority:** Should · **Effort:** M · **Depends on:** REQ-7.1, REQ-16.1

#### REQ-7.6 — HME-role access to the mobile app is restricted to Link Device
**Story:** As an HME staff member, I need the Arc Connect mobile app to show me **only** the "Link a device" capability — and none of the patient-facing features (therapy sessions, mood logging, surveys, inbox messaging, goals, education) — so that my mobile experience is limited to the field tool I actually use, and the app does not expose or imply clinical / patient functions that don't belong to my role.

**Acceptance criteria:**
1. On launch the mobile app reads the authenticated user's role from the shared session model (per LD-4) and routes to one of two distinct experiences: **provider-restricted mode** for HME staff, or the existing **patient/caregiver mode** for patient and caregiver accounts.
2. In provider-restricted mode the only home-screen action is **"Link a device"** (REQ-7.1). All patient-facing surfaces — therapy session list, mood, survey, inbox, goals, education content — are hidden and their navigation entries are removed.
3. In patient/caregiver mode the existing production patient experience is unchanged; nothing about that flow regresses, and provider-restricted UI elements are not shown.
4. Role gating is enforced **both at the UI layer** (no menu entries, no deep-link reachability) **and at the API layer**: patient-feature endpoints return 403 when called with an HME-role token, and the device-intake endpoint returns 403 when called with a patient/caregiver token.
5. ABMRC `super_admin` role is excluded from the mobile app entirely. Sign-in attempts with a super-admin account return a clear message directing the operator to the portal — no super-admin surfaces exist on mobile.
6. The role determination is sourced from a single authoritative claim in the session token issued by the shared auth core (REQ-2.4 / SAC REQ-2.7); the mobile app does not perform its own role inference, and changing a user's role in the portal takes effect on their next mobile session refresh.

**Priority:** Must · **Effort:** M · **Depends on:** REQ-2.1, REQ-2.4, REQ-2.6, REQ-7.1

---

### Epic E8: Therapy Session Data Pipeline

**Mission:** Ingest sessions from the device gateway and present them to clinical users.

#### REQ-8.1 — Therapy session ingestion API
**Story:** As the device-data gateway, I need a documented API to POST therapy sessions to the portal so that clinicians can see device activity.

**Acceptance criteria:**
1. `POST /api/v1/sessions` accepts JSON: device serial, session_uuid, started_at, duration_seconds, mode, modality (cough/clear), waveform samples, optional vitals (SpO₂, HR), optional peak metrics (peak pressure, peak flow, volume).
2. Authentication is HMAC-signed with a per-customer secret.
3. The patient is resolved via active device assignment; if no active assignment exists, the call returns 4xx with a structured error.
4. `session_uuid` makes the call idempotent — replays return 200 without creating duplicates.
5. Validation errors return structured 4xx; success returns 201 with the session ID.

**Priority:** Must · **Effort:** L · **Depends on:** REQ-7.2

#### REQ-8.2 — Session detail with waveform
**Story:** As a clinician, I need to see the pressure and flow waveform of a session so that I can sanity-check device performance.

**Acceptance criteria:**
1. Session detail page renders the waveform from the stored sample array.
2. Hover shows time and value; horizontal zoom is supported.
3. Optional vitals overlay (SpO₂, HR) when present.

**Priority:** Must · **Effort:** M · **Depends on:** REQ-8.1

#### REQ-8.3 — Per-patient sessions list
**Story:** As a clinician, I need to browse a patient's sessions chronologically so that I can spot adherence trends.

**Acceptance criteria:**
1. List shows newest-first, paginated 50 per page, with: started_at, duration, modality, mode, peak metrics where applicable.
2. Filters: modality, date range, completed/aborted.
3. Print-friendly version of the list is available.
4. The patient detail page also presents a 30-day calendar grid (one cell per day) summarizing per-day session count and modality, providing at-a-glance adherence pattern recognition complementary to the chronological list.

**Priority:** Must · **Effort:** S · **Depends on:** REQ-8.1

#### REQ-8.4 — Vitals integration display
**Story:** As a clinician, I need to see SpO₂ and HR captured during a session so that I can correlate device adherence with physiologic response.

**Acceptance criteria:**
1. Session detail header shows average SpO₂ and HR when present.
2. Patient-level chart trends per-day average SpO₂ over a configurable window.

**Priority:** Should · **Effort:** S · **Depends on:** REQ-8.1, REQ-6.4

---

### Epic E9: Adherence Calculation

**Mission:** Compute the 30-day adherence percentage that drives chips, alerts, and analytics.

#### REQ-9.1 — Nightly per-modality adherence calculation
**Story:** As a clinician, I need the 30-day adherence percentage to reflect actual prescribed-vs-completed sessions so that the chip on the patient row is trustworthy.

**Acceptance criteria:**
1. A scheduled job recomputes per-patient, per-modality adherence nightly for all active patients.
2. Definition: completed sessions ÷ prescribed sessions over the trailing 30 days, weighted across the patient's active modalities.
3. If `rx_frequency_per_day` is null, the chip displays "—".
4. The window is fixed at 30 days per LD-1.

**Priority:** Must · **Effort:** M · **Depends on:** REQ-6.1, REQ-8.1

#### REQ-9.2 — Adherence chip popover
**Story:** As a clinician, I need to hover an adherence chip and see a quick explanation so that I can act on it without leaving the list.

**Acceptance criteria:**
1. Popover shows: large percentage; completed of prescribed sessions in the last 30 days; trend over the last 7 days; narrative summary; active alerts; abbreviated patient journey.
2. Popover anchors to the chip and stays on screen at all viewport widths.
3. The patient-journey strip is rendered as a horizontal sequence of icons representing milestones (referral received, device assigned, first session, 30-day milestone, 60-day milestone, 90-day milestone, last session, hospitalization, discharge), each with the milestone date.
4. Popover content is supplied by a JSON endpoint at `GET /api/patients/<id>/chip/<modality>` so the same data can be consumed by other UI surfaces in the future.

**Priority:** Should · **Effort:** S · **Depends on:** REQ-9.1, REQ-10.4, REQ-5.1

#### REQ-9.3 — Adherence comparison view (network)
**Story:** As a group admin, I need to compare adherence distributions across satellites so that I can spot underperformers.

**Acceptance criteria:**
1. Comparison view renders side-by-side histograms across satellites in the network.
2. Buckets: 0–19, 20–39, 40–59, 60–79, 80–100 percent; unknown segregated.

**Priority:** Should · **Effort:** S · **Depends on:** REQ-9.1, REQ-14.1

---

### Epic E10: Alerts Engine & Workflow

**Mission:** Configurable rules that fire alerts; clinician workflow to acknowledge, resolve, and triage them.

#### REQ-10.1 — Alert rule editor (per organization)
**Story:** As a satellite-location admin or group admin, I need to define alert rules with metric, threshold, severity, and notification target so that I get warned when patients deviate.

**Acceptance criteria:**
1. Rule fields: name, description, metric, threshold value, window (hours), severity (info/warning/critical), notify channels (email, in-app, SMS), notification target (`admins_only` or `all_users` per LD-8; granular per-role targeting deferred to Release 2).
2. Release 1 metrics: missed_therapy_days, adherence_below_pct, device_offline_hours, pcf_drop_pct.
3. Rules can be activated and deactivated without delete.

**Priority:** Must · **Effort:** M · **Depends on:** REQ-3.5

#### REQ-10.2 — Hourly rule evaluation engine
**Story:** As the product, I need a backend job that evaluates active rules against current patient state hourly so that alerts fire when thresholds are crossed.

**Acceptance criteria:**
1. The job iterates active rules × in-scope patients and creates an alert when the metric crosses the threshold.
2. Deduplication: do not re-fire the same rule on the same patient within the rule's window.
3. Each new alert writes an audit-log event and queues notifications.
4. Performance target: ≤ 2 minutes for 10,000 patients × 20 rules.

**Priority:** Must · **Effort:** L · **Depends on:** REQ-10.1, REQ-9.1

#### REQ-10.3 — Parent-managed vs satellite-managed alert policy
**Story:** As a group admin, I need to choose whether all my satellites share one rule set or each satellite manages its own so that I can centralize clinical standards when needed.

**Acceptance criteria:**
1. The main organization has a setting: `alert_rules_source ∈ {location, parent}`.
2. When `parent`: satellite admins see the main organization's rules read-only; the engine evaluates the main organization's rules across all satellites.
3. When `location`: each satellite manages its own rules independently.

**Priority:** Must · **Effort:** S · **Depends on:** REQ-10.1

#### REQ-10.4 — Acknowledge, resolve, and bulk action alerts
**Story:** As a clinician, I need to acknowledge alerts I have seen and resolve those I have actioned so that my queue stays focused.

**Acceptance criteria:**
1. The alerts list supports per-row actions and multi-select bulk actions: acknowledge, resolve.
2. Per-alert: spawn a follow-up task (REQ-11.2).
3. Acknowledgment and resolution write audit-log events with the actor.

**Priority:** Must · **Effort:** S · **Depends on:** REQ-10.2, REQ-11.2

#### REQ-10.5 — Network alerts rollup (group admin)
**Story:** As a group admin, I need a cross-satellite alerts view so that I can see where attention is needed across my network.

**Acceptance criteria:**
1. The view aggregates open alerts across the main organization's satellites.
2. Filters: satellite, severity, rule.
3. Each row identifies the owning satellite.

**Priority:** Should · **Effort:** S · **Depends on:** REQ-10.4

---

### Epic E11: Tasks Workflow

**Mission:** Track follow-up work — alert-spawned and standalone — with assignment, comments, and completion.

#### REQ-11.1 — Create a standalone task
**Story:** As any clinical user, I need to create a task that is not tied to an alert so that I can record administrative follow-ups.

**Acceptance criteria:**
1. Form captures: title, description, priority (high/normal/low), due date/time, assignee, optional patient.
2. The creator becomes the default `created_by` user.
3. Tasks default to `status=todo`.

**Priority:** Must · **Effort:** S · **Depends on:** REQ-3.5, REQ-4.1

#### REQ-11.2 — Spawn a task from an alert
**Story:** As a clinician, I need to convert an alert into a tracked task so that follow-up does not get lost.

**Acceptance criteria:**
1. "Create task" action on an alert pre-fills the patient and a default title.
2. The task is linked to the alert; resolving the alert can also auto-resolve linked open tasks (configurable).
3. Resolution links are bidirectional: closing the task can auto-resolve the alert (configurable).

**Priority:** Must · **Effort:** S · **Depends on:** REQ-11.1, REQ-10.4

#### REQ-11.3 — Task list with filters and bulk actions
**Story:** As an admin, I need a task list with filters and bulk actions so that I can manage my team's queue.

**Acceptance criteria:**
1. List shows: title, patient, assignee, priority, due, status, age.
2. Filters: status, assignee, priority, patient, alert linkage, date range.
3. Bulk actions: change status, reassign.

**Priority:** Must · **Effort:** S · **Depends on:** REQ-11.1

#### REQ-11.4 — Reassign and comment on a task
**Story:** As any user assigned to a task, I need to reassign and comment so that work transitions are visible to the team.

**Acceptance criteria:**
1. Per-task reassignment writes an activity log entry.
2. Free-text comments are captured chronologically and visible to all who can see the task.
3. Closing a task records the completing user and timestamp.

**Priority:** Must · **Effort:** S · **Depends on:** REQ-11.1

---

### Epic E12: Patient Engagement (Inbox)

**Mission:** Two-way messaging, daily mood, 30/60/90-day surveys, and the unified inbox triage queue.

#### REQ-12.1 — Two-way patient messaging
**Story:** As a patient (via the mobile app), I need to send a message to my care team so that I can ask questions outside of business hours.

**Acceptance criteria:**
1. Inbound messages from the mobile app create a new inbox item and a message thread.
2. Provider replies post back through the same thread.
3. Messages are organized by thread; a thread is rooted at the first message.
4. Provider's top-nav inbox link displays an unread badge.

**Priority:** Must · **Effort:** M · **Depends on:** REQ-5.4

#### REQ-12.2 — Daily mood check-in capture
**Story:** As a patient (via the mobile app), I need to log my daily mood with an optional free-text note so that my care team can spot deteriorations.

**Acceptance criteria:**
1. Mood capture (sad/meh/ok/happy) is always recorded.
2. The free-text response is gated by the organization's `mood_response_enabled` setting.
3. An inbox item is created only when mood is sad or meh AND a response_text is present.

**Priority:** Must · **Effort:** S · **Depends on:** REQ-12.4

#### REQ-12.3 — 30/60/90-day patient surveys
**Story:** As the product, I need surveys to be auto-sent at 30, 60, and 90 days from device assignment so that we capture longitudinal patient-reported outcomes.

**Acceptance criteria:**
1. A daily job creates a `patient_surveys` row when a patient hits each milestone.
2. The mobile app delivers the curated 5-question instrument; Release 1 ships ABMRC's questions only (LD-2).
3. Score is computed as the average of Q1–Q5 (1–5 ratings) scaled to 0–100.
4. Patients can opt out per milestone; opt-out reason is captured and the milestone shows "Opted out" instead of "Not completed."

**Priority:** Must · **Effort:** M · **Depends on:** REQ-7.2

#### REQ-12.4 — Unified inbox queue
**Story:** As a satellite-location admin or clinician, I need a unified inbox of messages, mood notes, and completed surveys so that I can triage patient engagement in one place.

**Acceptance criteria:**
1. Each inbox item references one underlying record (message · survey · mood) via (kind, ref_id).
2. Per item: assign to a user; change status (unread → read → resolved); reply (for messages).
3. Replying to a message resolves the inbox item and any linked open tasks.
4. The inbox respects the organization's `messaging_enabled` toggle.

**Priority:** Must · **Effort:** M · **Depends on:** REQ-12.1, REQ-12.2, REQ-12.3, REQ-3.7

#### REQ-12.5 — Engagement feature toggles
**Story:** As a satellite-location admin or group admin, I need to disable messaging or mood-response so that my team is not overwhelmed by inbound traffic if we cannot staff it.

**Acceptance criteria:**
1. Two toggles per organization: messaging_enabled, mood_response_enabled.
2. A main organization "off" overrides children's "on".
3. When messaging is off: the inbox nav link is hidden; the patient mobile composer is hidden via the feature-gating endpoint.

**Priority:** Must · **Effort:** S · **Depends on:** REQ-12.4

#### REQ-12.6 — Patient goals display and management
**Story:** As a clinician, I need to see and manage the goals a patient is tracking in the Arc Connect mobile app so that the care team can reinforce and adjust the patient's commitments alongside therapy adherence.

**Acceptance criteria:**
1. The patient detail page presents the patient's active goals as captured in `patient_goals`, with goal type (therapy_cough, therapy_clear, vest, breathing_treatment, steps, sleep), target value, unit, start date, and end date if any.
2. The system renders per-goal progress (actual vs target) over the trailing 30 days using `patient_goal_log` daily-actual rows, where BiWaze therapy goals derive their actuals from `therapy_sessions`.
3. The clinician can end an active goal and start a new one; goal history is preserved.
4. Goal data is read-write for clinicians in the portal and is synchronized with the patient mobile app (mobile remains the primary editor).

**Priority:** Must · **Effort:** M · **Depends on:** REQ-5.1, REQ-8.1

#### REQ-12.7 — Mobile-app feature-gating endpoint
**Story:** As the patient mobile app, I need an authoritative API that returns the per-patient feature flags configured on the portal so that the mobile UI mirrors the org's engagement settings (messaging on/off, mood-response on/off, etc.).

**Acceptance criteria:**
1. The system exposes `GET /api/patient/<id>/features` returning the feature flags applicable to the patient: messaging_enabled, mood_response_enabled, surveys_enabled, plus any future per-org engagement toggles.
2. The flag values are derived from the patient's organization's settings, applying the parent-override rule (a main organization with messaging_enabled=0 overrides the satellite's setting per REQ-12.5 AC-2).
3. The endpoint is authenticated via the same shared-database session model used by the existing mobile app (per LD-4) — no new portal-side auth scheme is introduced in Release 1.
4. Response payload is stable and versioned; future flag additions append fields and do not remove or rename existing ones.

**Priority:** Must · **Effort:** S · **Depends on:** REQ-12.5

---

### Epic E13: Referral Network Management

**Mission:** Maintain referring-clinic and referring-provider directories with referral history per patient.

#### REQ-13.1 — Manage referring clinics
**Story:** As a satellite-location admin, I need to add, edit, and deactivate referring clinics so that my team has an accurate directory.

**Acceptance criteria:**
1. Per clinic: name, NPI, phone, email, website, address, free-text notes.
2. Soft-delete via `is_active=0` is preferred over hard delete to preserve history.
3. Clinic detail page summarizes: provider count, total patients, active patients, referrals in last 30/90/365 days.

**Priority:** Must · **Effort:** S · **Depends on:** REQ-3.5

#### REQ-13.2 — Manage referring providers within a clinic
**Story:** As a satellite-location admin, I need to manage individual MDs, NPs, and PAs within each clinic so that I can credit prescriptions to a specific person.

**Acceptance criteria:**
1. Per provider: first/last name, credentials, specialty, NPI, phone, email, free-text notes, parent clinic.
2. Soft-delete via `is_active=0`.

**Priority:** Must · **Effort:** S · **Depends on:** REQ-13.1

#### REQ-13.3 — Per-patient referral history
**Story:** As a satellite-location admin, I need to see every referrer a patient has had over time so that I can answer "who originally sent us this patient?"

**Acceptance criteria:**
1. Patient detail shows current and historic referring clinic and provider with assignment dates.
2. Reassignment writes a new history row and sets `removed_at` on the previous active row.

**Priority:** Must · **Effort:** S · **Depends on:** REQ-5.1, REQ-13.1

#### REQ-13.4 — Clinic productivity report
**Story:** As a satellite-location admin or account executive, I need a per-clinic referral count over a date range so that I know which clinics to nurture.

**Acceptance criteria:**
1. Clinic list shows: total patients, referrals in 30 / 90 / 365 days; sortable.
2. Date-range filter; CSV export of the visible rows.

**Priority:** Should · **Effort:** S · **Depends on:** REQ-13.1, REQ-15.4

---

### Epic E14: Population Health & Heat Map

**Mission:** Network-rollup analytics and the geographic + abstract lung population-health heat map.

#### REQ-14.1 — Network rollup overview
**Story:** As a group admin, I need a single page that summarizes every satellite under my main organization so that I can spot underperformers quickly.

**Acceptance criteria:**
1. Per-satellite: patient count, at-risk count, average adherence, active alerts (overall and critical), devices in use, leaderboard rank across configurable metrics.
2. Network-wide adherence distribution histogram.
3. Page renders in ≤ 1.5 seconds for organizations up to 5,000 active patients.
4. **Embedded heat map.** The geographic / lung-view heat map (REQ-14.2 / REQ-14.3) is embedded **directly on the network rollup dashboard** as a full-width card; it is not a separate top-level navigation destination. Clicking through to a dedicated full-page view remains available for users who want the timelapse player and per-layer config, but the dashboard surface is the primary point of consumption.
5. **Map / Lung selector at the dashboard level.** The Map vs Lung view switch is exposed as prominent pill-style buttons in the dashboard card header (not buried inside the embedded view's chrome) so the user can flip representations without entering a sub-page. The active selection is visually distinct, keyboard-accessible, and persists for the duration of the session.

**Priority:** Must · **Effort:** M · **Depends on:** REQ-9.1, REQ-10.4, REQ-14.2, REQ-14.3

#### REQ-14.2 — Heat map: geographic view
**Story:** As a group admin or satellite-location admin, I need a country map showing my patient population by region with a 12-month timelapse so that I can see growth, risk clusters, and adherence patterns.

**Acceptance criteria:**
1. Map view plots ZIP-3 regions on a US states basemap as proportional-symbol circles (size = patient count, color = metric value).
2. Scroll-zoom and drag-pan are supported (scale extent 1× to 12×).
3. **Default initial state: full country (zoomed out).** On every load — including after a layer change — the map presents the full continental US view with no auto-zoom into data clusters. Auto-fit-to-data is an explicit on-demand action, not a startup default. Rationale: the default should always show the user the full picture so regional patterns are visible in context; zooming in is a deliberate user choice.
4. Manual controls: zoom in, zoom out, fit-to-data, reset to full country.
5. **User-applied zoom is preserved** across layer-switch interactions. Switching from one metric layer to another does not reset the zoom transform — the user keeps the view they framed.
6. The geographic view applies HIPAA Safe Harbor cell suppression (≥ 11 patients per region) in production deployments.

**Priority:** Must · **Effort:** L · **Depends on:** REQ-14.6

#### REQ-14.3 — Heat map: abstract lung view
**Story:** As any clinical user, I need an abstract view that places region bubbles inside a stylized lung so that population pattern is readable when geography does not matter.

**Acceptance criteria:**
1. The lung view places the same region bubbles inside two anatomical lung lobes (right = 3 lobes, left = 2 lobes with cardiac notch).
2. The same metric, layer, and timelapse are shared between map and lung views; a tab toggle switches between them.
3. The lung view is performant for at least 100 region bubbles (force simulation converges within 2 seconds).

**Priority:** Must · **Effort:** M · **Depends on:** REQ-14.6

#### REQ-14.4 — Heat-map metric layers
**Story:** As any clinical user, I need multiple data layers in the heat map so that I can answer different operational questions with the same view.

**Acceptance criteria:**

Layers shipped in Release 1:
1. Active patients (volume).
2. Average 30-day adherence.
3. Active alerts (overall and critical).
4. New referrals this month.
5. Active referring clinics this month.
6. Capped-rental month 10–13.
7. High-risk composite (adherence < 60% AND open alert this month).
8. Patient survey score (avg of completed 30/60/90-day surveys).
9. Discontinuations this month.
10. Mobile-app adoption.

User-visible copy and labelling:

11. The user-visible aggregation unit is labelled "region" throughout the heat-map UI, not "ZIP-3 region" or "ZIP-3"; the underlying ZIP-3 prefix may appear as a tooltip subtitle ("ZIP 802xx area") but never as the primary label.
12. Time-binned metrics use month-name labels ("Jun 2025", "Jul 2025", …); status text and tooltips use "this month" rather than "in bin" or "in this bin".
13. Patient-survey aggregate is labelled "Patient survey score (avg)"; the term "PRO" or "Patient Reported Outcome" is not used in the user-visible heat-map UI.

**Priority:** Must · **Effort:** M · **Depends on:** REQ-14.2, REQ-14.3, REQ-14.6

#### REQ-14.5 — Per-organization layer customization
**Story:** As a group admin or satellite-location admin, I need to choose which heat-map layers appear in my organization's dropdown so that I am not cluttered by metrics we do not track.

**Acceptance criteria:**
1. Settings page exposes a checkbox per layer; at least one must remain selected.
2. Group admin's selection applies to the network rollup view; satellite admin's selection applies to that satellite.
3. Selection is persisted per organization.

**Priority:** Must · **Effort:** S · **Depends on:** REQ-14.4

#### REQ-14.6 — Time-binned snapshot store
**Story:** As the product, I need a daily snapshot of population metrics by region so that the heat-map timelapse reflects actual history rather than replicating the current value across all bins.

**Acceptance criteria:**
1. A nightly job records: organization × region × metric × date → value, denominator.
2. The heat-map data API reads from snapshots for time-binned metrics.
3. Snapshots are retained for at least 18 months to support the 12-month timelapse plus seasonal comparisons.

**Priority:** Must · **Effort:** L · **Depends on:** REQ-1.1

#### REQ-14.7 — Heat-map drill-down to patient list
**Story:** As a clinician, I need to click a region on the heat map and see the patients behind that bubble so that I can act on the insight.

**Acceptance criteria:**
1. Clicking a region opens a panel listing the patients in that region (respecting tenant scope and PHI suppression).
2. The panel includes a link "Open in patients view" that pre-applies the region filter.
3. Drill-down clicks write an audit-log event.

**Priority:** Should · **Effort:** M · **Depends on:** REQ-14.2, REQ-5.6

#### REQ-14.8 — ABMRC state-level map
**Story:** As an ABMRC operator, I need a national state-level map of patients, devices, and alerts so that I can monitor overall platform health.

**Acceptance criteria:**
1. ABMRC console shows a US states choropleth with tabs: patients · devices · alerts.
2. Data is de-identified by design (state-level only; no patient-level views).
3. The view excludes organizations that have no `active` BAA on file (i.e., the most recent BAA is `superseded` without a replacement, or `terminated`).

**Priority:** Should · **Effort:** M · **Depends on:** REQ-3.3, REQ-16.1

#### REQ-14.9 — Cross-patient comparison view
**Story:** As a clinician, I need to select two or more patients and view their adherence, sessions, and clinical metrics side-by-side so that I can compare therapy response across cohorts (e.g., similar diagnoses, same Rx settings).

**Acceptance criteria:**
1. The patients list supports multi-select; selection of 2-6 patients exposes an "Open in compare view" action.
2. The compare view places one column per selected patient and renders, for each patient: 30-day adherence by modality, total session count over the trailing 90 days, last clinical observation summary, active alert count, and Rx settings summary.
3. The view supports a single-toggle "anonymize" mode that replaces patient names with sequential identifiers (P1, P2, …) for screenshot or teaching use.
4. The view respects tenant scope and PHI-suppression policy; it cannot include patients outside the user's scope.

**Priority:** Should · **Effort:** M · **Depends on:** REQ-5.6, REQ-9.1

---

### Epic E15: Reporting & Compliance

**Mission:** Patient-level clinical reports, organization-level audit log, retention policy.

#### REQ-15.1 — Patient therapy summary report
**Story:** As a clinician, I need a one-page therapy summary I can hand to a referring physician so that they see how their patient is doing.

**Acceptance criteria:**
1. Report covers a configurable date range (default trailing 90 days).
2. Content: adherence by modality, session count, peak pressures, symptom trends, hospitalizations.
3. Both screen and print-friendly views are produced.
4. Report generation writes a `report_generate` audit-log event.

**Priority:** Must · **Effort:** M · **Depends on:** REQ-9.1, REQ-8.3, REQ-6.4

#### REQ-15.2 — Organization audit log
**Story:** As a satellite-location admin or group admin, I need to see who at my organization accessed which patient when so that I can answer compliance audits.

**Acceptance criteria:**
1. Log shows: timestamp, user, event type, patient subject, ref type and ID, free-text detail.
2. Filters: user, event type, date range, patient.
3. Group admins see all child satellites' logs; satellite admins see only their own.

**Priority:** Must · **Effort:** S · **Depends on:** REQ-1.4

#### REQ-15.3 — Reciprocal audit (ABMRC accesses visible to customer)
**Story:** As a group admin, I need a tab that specifically shows ABMRC access events on my data so that I can satisfy our accounting-of-disclosures obligation.

**Acceptance criteria:**
1. A distinct tab/filter in the audit log surfaces events with `is_external_access=1`.
2. Each event displays the ABMRC operator name, the required justification text, and what was viewed.
3. Justification is required when ABMRC views a patient detail (REQ-16.4).

**Priority:** Must · **Effort:** S · **Depends on:** REQ-15.2, REQ-16.4

#### REQ-15.4 — CSV export of audit log
**Story:** As a group admin, I need to download an audit-log CSV for a date window so that I can share with our compliance officer.

**Acceptance criteria:**
1. Export respects the current filters and date range.
2. Streamed response handles tens of thousands of rows without timeouts.
3. The export action itself is logged as `data_export`.

**Priority:** Should · **Effort:** S · **Depends on:** REQ-15.2


---

### Epic E16: ABMRC Super-Admin Console

**Mission:** Manufacturer-side workflows: customer fleet oversight, BAA management, drill-in support, justified PHI access.

#### REQ-16.1 — ABMRC dashboard
**Story:** As an ABMRC operator, I need to see the customer fleet at a glance so that I can prioritize support work.

**Acceptance criteria:**
1. Dashboard shows the customer organization list with: status, BAA status (`active` / `none on file` / `terminated`), patient count, devices, last-active.
2. Filters: status (pending_setup/active/suspended); BAA status (active / no active BAA).
3. Sort by any column.
4. **Pending signups badge** — the dashboard displays a count badge for signup requests in `pending_review` or `info_requested` status (per REQ-3.9), linking to the signup review queue. The badge is visible to ABMRC operators only; counts of zero are suppressed.

**Priority:** Must · **Effort:** S · **Depends on:** REQ-3.4, REQ-3.9

#### REQ-16.3 — Drill-in to a customer organization (read-only)
**Story:** As an ABMRC operator, I need to view a customer's portal as if I were their group admin so that I can troubleshoot issues over a support call.

**Acceptance criteria:**
1. "Access" action on a customer organization sets a session flag and routes the operator into the customer's view.
2. All mutating actions are blocked under this session flag; a banner persists across every page: "🔒 You are viewing X as ABMRC support — read-only access under signed BAA."
3. An exit button returns the operator to the ABMRC dashboard.

**Priority:** Must · **Effort:** M · **Depends on:** REQ-3.3, REQ-3.1

#### REQ-16.4 — Justification-required for ABMRC patient view
**Story:** As a group admin, I need ABMRC operators to provide a written justification before viewing my patients so that the access trail tells me why someone looked.

**Acceptance criteria:**
1. While drilled-in, clicking a patient detail prompts the operator for a justification (≥ 20 characters).
2. The justification is stored on the audit-log event for that view.
3. The reciprocal audit view (REQ-15.3) displays the justification per row.

**Priority:** Must · **Effort:** M · **Depends on:** REQ-16.3, REQ-15.3

#### REQ-16.5 — Suspend organization with reason
**Story:** As an ABMRC operator, I need to suspend a customer organization with a structured reason so that handoffs make sense later.

**Acceptance criteria:**
1. Suspend action requires a reason category (BAA terminated · unpaid invoice · contract dispute · other) plus optional free-text notes.
2. The reason is shown in the ABMRC dashboard alongside the organization's status.
3. Reactivation requires a confirmation; the reactivation event is also audit-logged.

**Priority:** Must · **Effort:** S · **Depends on:** REQ-3.4

---

### Epic E17: Notifications Infrastructure

**Cross-reference stub.** Requirements for this epic are canonical in the **NFR** companion document (3 reqs: REQ-17.1, REQ-17.2, REQ-17.3). The Appendix A inventory in §8 lists each REQ with its Source Doc.

---

### Epic E18: Operational Readiness

**Mission:** Make the platform measurable, performant, browser-portable, and resilient.


#### REQ-18.8 — Verification & Validation (V&V) plan and execution
**Story:** As Quality Assurance and Regulatory, I need a formal V&V plan and execution record covering every Must requirement so that ABMRC and customers can sign off on the platform's fitness for purpose.

**Acceptance criteria:**
1. A V&V plan documents: scope (in-scope and out-of-scope requirements), traceability matrix (every Must requirement → one or more verification test cases → one or more validation scenarios), pass/fail criteria, environment (which staging configuration), and roles (who executes, who signs off).
2. **Verification** ("did we build the thing right"): each Must requirement has at least one executable test case that traces back to its acceptance criteria. Test results, including failures and fixes, are captured in a V&V report.
3. **Validation** ("did we build the right thing"): defined real-world scenarios — e.g., onboarding a new customer with e-signed BAA, assigning a device to a patient with e-signed consent, generating a 30/60/90-day survey, escalating an alert into a task — are walked through end-to-end against staging by a clinical and operational SME on each side, with results documented.
4. The V&V report is signed by Engineering, QA, and Regulatory (or the equivalent product owner) before the release tag is created.
5. Failed test cases either (a) block release until fixed and re-tested, or (b) are formally accepted with a documented rationale (waiver) by the same sign-off authority.

**Priority:** Must · **Effort:** L · **Depends on:** REQ-18.4, REQ-18.5, REQ-18.6, REQ-18.7

#### REQ-18.9 — User Acceptance Testing (UAT) with design partners
**Story:** As Product, I need named design-partner customers to exercise the production-equivalent build in their own workflow and sign off on acceptance so that GA is validated by the actual users, not just internal staff.

**Acceptance criteria:**
1. At least two design-partner customers (one main organization with multiple satellites, one stand-alone satellite) are nominated and onboarded into a UAT environment that mirrors production (data isolated from real PHI; or a customer's own data with explicit BAA and acceptance-test scope).
2. UAT scope covers the documented user journeys: ABMRC onboarding (e-signed and uploaded BAA paths), satellite admin onboarding users, clinical user managing a patient end-to-end (Rx → device assignment with e-sign → first session → adherence chip → alert → task), inbox triage, network rollup and heat map, audit log review.
3. Each design partner provides written acceptance (sign-off form per organization) covering: the journeys executed, defects found, defects accepted, and any blockers that must be fixed before GA.
4. UAT defects are triaged in collaboration with the design partner; blockers fix-and-retest before GA, non-blockers are tracked in the post-GA backlog.
5. UAT runs against a feature-frozen build; only blocker fixes are accepted into the build during UAT.

**Priority:** Must · **Effort:** L · **Depends on:** REQ-18.8


#### REQ-18.12 — Usability engineering per IEC 62366
**Story:** As Usability Engineer, I need a documented usability requirement set and formative + summative usability evaluations so that the portal meets the use-related risk control expectations of IEC 62366.

**Acceptance criteria:**
1. A Usability Plan documents the intended use, user profiles, use environment, primary operating functions, and the use-related risk profile (cross-referenced with the Risk Management File and Cybersecurity Risk Management Plan).
2. Formative usability evaluations are executed during development at defined milestones (after S5, S11, and S16); each evaluation produces findings tracked to remediation.
3. A summative usability evaluation is executed before GA against representative users (clinicians, satellite admins, ABMRC operators) covering critical tasks; results are documented in a Usability Engineering Report.
4. The Usability File compiles the plan, evaluation reports, findings, mitigations, and residual use-related risks; it is signed by the Usability Engineer and Risk Manager prior to release.

**Priority:** Must · **Effort:** L · **Depends on:** REQ-18.7, REQ-21.1

---

### Epic E19: Document Signing & Delivery

**Mission:** Provide a single document-lifecycle layer that supports both e-signature and pre-signed-PDF upload for any document the portal handles (BAA, patient consent, future templates), plus the ability to email a document from inside the portal.

This epic underpins REQ-3.3 (BAA) and REQ-7.2 (patient consent). The same document-record schema, signature audit trail, and email pipeline serve every document type — adding a new document template (for example, a research-study consent in Release 2) requires no architectural change.


#### REQ-19.2 — Document template management
**Story:** As an ABMRC operator, I need to manage versioned document templates (BAA, patient consent) so that all customers receive the current legally approved language.

**Acceptance criteria:**
1. Each template has: name, document_type (`baa` · `patient_consent` · `other`), version number, effective_from date, status (`draft` · `active` · `retired`), source PDF or generated layout, merge-field definitions.
2. Only one `active` version per document_type at a time; a new active version retires the previous one.
3. Sent envelopes are pinned to the template version that was active at send time; later template changes do not retroactively alter in-flight signatures.
4. ABMRC operators upload new template versions; customer admins cannot.

**Priority:** Must · **Effort:** M · **Depends on:** REQ-19.1

#### REQ-19.3 — Send BAA for e-signature
**Story:** As an ABMRC operator, I need to send a customer's BAA for e-signature directly from the portal so that I do not have to manage a separate signing workflow outside the system.

**Acceptance criteria:**
1. The new-organization or BAA-renewal flow offers two paths: "Send for e-signature" or "Upload pre-signed PDF" (REQ-19.4).
2. The e-signature path requests signer name, signer title, signer email, optional cc recipients; merges these into the active BAA template; creates an envelope via REQ-19.1.
3. The customer's group admin receives the signing email; status updates are reflected in the ABMRC dashboard within 60 seconds of provider webhook.
4. On signature, the signed PDF is stored per REQ-3.3 with `source=e_signature`.

**Priority:** Must · **Effort:** M · **Depends on:** REQ-19.1, REQ-19.2, REQ-3.3

#### REQ-19.4 — Upload pre-signed BAA
**Story:** As an ABMRC operator, I need to upload a pre-signed BAA PDF for customers who execute the contract outside the portal so that those customers can be onboarded without forcing the e-signature flow on them.

**Acceptance criteria:**
1. Upload form accepts PDF up to 10 MB; the operator records signed_date, effective_from, signer name and title. (BAAs do not have an expiration date — see REQ-3.3.)
2. The record is stored per REQ-3.3 with `source=uploaded_pdf`; no e-signature envelope is created.
3. The upload action is audit-logged with the operator's user ID.

**Priority:** Must · **Effort:** S · **Depends on:** REQ-3.3

#### REQ-19.5 — Send patient consent for e-signature
**Story:** As a clinician, I need to send the patient-consent document for e-signature when I assign a device so that the patient can sign from home without coming back to the office.

**Acceptance criteria:**
1. The device-assignment flow offers two paths: "Send for e-signature" or "Upload pre-signed PDF" (REQ-19.6).
2. The e-signature path requires the patient's email; merges the active patient_consent template with patient name, MRN, device serial, modality; creates an envelope via REQ-19.1.
3. The device assignment is created in `pending_consent` status; the device does not flip to `in_use` until the consent is signed.
4. Status updates from the provider are reflected on the patient detail and device pages within 60 seconds.
5. Operators can resend or cancel the envelope; cancellation rolls the assignment back.

**Priority:** Must · **Effort:** M · **Depends on:** REQ-19.1, REQ-19.2, REQ-7.2

#### REQ-19.6 — Upload pre-signed patient consent
**Story:** As a clinician, I need to upload a paper-signed consent for patients who cannot use e-signature so that paper visits remain supported.

**Acceptance criteria:**
1. Upload form accepts PDF / JPG / PNG up to 10 MB.
2. The consent record is stored per REQ-7.2 with `source=uploaded_pdf`.
3. The device-assignment status flips to `in_use` immediately on upload.

**Priority:** Must · **Effort:** S · **Depends on:** REQ-7.2

#### REQ-19.7 — Document envelope status tracking
**Story:** As an ABMRC operator or clinician, I need to see the live status of every envelope I have sent so that I can chase signers who have not yet signed.

**Acceptance criteria:**
1. A unified "Pending signatures" list shows: document_type, recipient, sent_at, last_status (sent / opened / signed / declined / expired / voided), days outstanding, action buttons.
2. Status is derived from provider webhook events; manual re-sync is available if a webhook was missed.
3. Per-envelope actions: resend reminder, void / cancel, view current PDF state.
4. ABMRC operators see all envelopes in their scope; satellite users see envelopes for their satellite's patients only.

**Priority:** Must · **Effort:** M · **Depends on:** REQ-19.1

#### REQ-19.8 — Email a document from the portal
**Story:** As any clinical user, I need to email a document (signed BAA, signed consent, therapy summary report) directly from the portal so that I can share it with a referring physician or the patient without leaving the workflow.

**Acceptance criteria:**
1. From a document's detail view, the user clicks "Email" and enters recipient(s), subject (pre-populated from a template), and body.
2. The email is sent via the transactional email pipeline (REQ-17.1) with the document attached.
3. Each send is logged in the document's history with sender, recipient(s), timestamp.
4. Recipients are validated as email addresses; the user is warned if they are emailing PHI to a non-organization-domain address (warning, not block).

**Priority:** Must · **Effort:** M · **Depends on:** REQ-17.1, REQ-15.1, REQ-19.7

#### REQ-19.9 — Reminder and cancellation workflow
**Story:** As an operator, I need automatic reminder emails for pending envelopes and a one-click cancellation so that signers do not stall and bad sends can be undone.

**Acceptance criteria:**
1. The system sends a reminder email at 3, 7, and 14 days after the envelope is sent if it has not been signed; reminders stop on any terminal status.
2. Reminders are routed through REQ-19.1's provider when the provider supports it; otherwise the portal sends them via REQ-17.1.
3. Manual "Resend reminder" is available at any time.
4. "Void / cancel" terminates the envelope, marks it voided in the provider, and writes an audit-log event.

**Priority:** Should · **Effort:** S · **Depends on:** REQ-19.1, REQ-19.7

#### REQ-19.10 — Signature audit trail
**Story:** As a compliance officer, I need a tamper-evident audit trail of every signature event so that I can produce evidence in case of dispute.

**Acceptance criteria:**
1. For each envelope, the system stores: every status transition with timestamp and source (provider webhook payload digest), signer IP and user agent (from the provider's certificate of completion), the final signed PDF, and the provider's signed-document hash.
2. The audit trail is exportable as a single PDF (provider's certificate of completion plus the signed document).
3. Audit-trail rows are append-only; no edits possible.

**Priority:** Must · **Effort:** S · **Depends on:** REQ-19.1, REQ-1.4

---

### Epic E20: Privacy & Localization Forward-Compatibility

**Cross-reference stub.** Requirements for this epic are canonical in the **SAC** companion document (10 reqs: REQ-20.1 through REQ-20.10). The Appendix A inventory in §8 lists each REQ with its Source Doc.

---

### Epic E21: Cybersecurity Risk Management

**Cross-reference stub.** Requirements for this epic are canonical in the **CSR** companion document (8 reqs: REQ-21.1 through REQ-21.8). The Appendix A inventory in §8 lists each REQ with its Source Doc.

---

### Epic E22: Cross-Cutting Strategic Needs

**Mission:** Capture customer-strategic needs that span multiple capability areas — privacy/compliance, operational reliability, environment compatibility, future EU/locale readiness, platform maintainability — so that Non-Functional, Cybersecurity, and Software Architecture Constraint requirements have explicit User Need parents for traceability.

**Why this epic exists.** ~39 system requirements live canonically in NFR / CSR / SAC rather than in the URS body. Each of those system requirements still needs a parent User Need to satisfy IEC 62304 traceability. Some trace to a specific URS-X.Y (e.g., SAC REQ-1.4 audit primitive → URS REQ-15.2 audit log). The rest trace to the umbrella strategic needs captured here — legitimate stakeholder-voiced requirements that customer organizations institutionally hold, even when cross-cutting rather than feature-specific.

#### REQ-22.1 — Compliance & data-protection posture
**Story:** As a customer organization, I need PHI handled per HIPAA, EU MDR 2017/745, and our applicable privacy regulations so that we can use Arc Connect Portal under our compliance program without residual contractual or regulatory risk.

**Acceptance criteria:**
1. The portal's data-handling architecture, security controls, and audit trail are documented, signed, and verifiable at any time during the platform's lifecycle.
2. The cybersecurity workstream (Epic E21) and privacy primitives (REQ-20.1–20.6) demonstrably implement this posture.
3. The Cybersecurity Risk Assessment and Control Document (REQ-21.7) is signed by the Risk Manager + QA/RA Head before GA, with all High and Very High residual risks closed or formally waived.
4. The pen-test report (REQ-18.4) shows zero High findings or all are remediated before GA.

**Priority:** Must · **Effort:** L · **Depends on:** Epic E21, REQ-3.1, REQ-3.3, REQ-18.4, REQ-18.10, REQ-18.11

#### REQ-22.2 — Operational reliability
**Story:** As a customer organization, I need the portal to operate reliably so that our clinical workflows are not interrupted by platform issues outside our control.

**Acceptance criteria:**
1. The portal achieves the documented performance targets (REQ-18.5) under realistic load.
2. Operational issues (job failures, error-rate spikes, latency degradation) are detected by ops alerts within five minutes (REQ-18.1, REQ-18.2).
3. The portal recovers from data-loss scenarios within RTO ≤ 4 hours and RPO ≤ 24 hours (REQ-18.3).
4. Notifications (alerts, OTP delivery, invitations) are delivered through reliable transactional pipelines (REQ-17.1, REQ-17.2).
5. End users see informative error pages with trace IDs rather than stack traces or blank pages (REQ-1.6).

**Priority:** Must · **Effort:** L · **Depends on:** REQ-1.2, REQ-1.5, REQ-1.6, REQ-17.1, REQ-17.2, REQ-17.3, REQ-18.1, REQ-18.2, REQ-18.3, REQ-18.5, REQ-15.5

#### REQ-22.3 — Standard-environment access
**Story:** As a customer organization, I need the portal accessible from our standard end-user environment so that our team can use it without IT bottlenecks or special-environment requirements.

**Acceptance criteria:**
1. The portal renders correctly on the documented browser-support matrix (REQ-18.6).
2. The portal meets WCAG 2.1 AA accessibility conformance (REQ-18.7), supporting screen readers and keyboard-only operation.
3. The portal does not require the customer's IT team to install additional plugins, browser extensions, or proprietary client software.

**Priority:** Must · **Effort:** M · **Depends on:** REQ-18.6, REQ-18.7

#### REQ-22.4 — EU and multi-locale readiness for 2027 expansion
**Story:** As a future customer (or as a current customer with EU operations), I need the portal ready to serve EU patients and multi-locale users by 2027 so that Arc Connect can support the EU expansion without rebuilding the data layer.

**Acceptance criteria:**
1. Each main organization can declare a data-residency region; selecting an EU region in 2027 routes blob storage to EU infrastructure without code change (REQ-20.4).
2. Personal-data records carry data-subject identifiers so GDPR right-of-access and right-of-erasure can be implemented as 2027 user-facing features without schema migration (REQ-20.1, REQ-20.5, REQ-20.6).
3. Consent records are captured throughout Release 1 operation so the 2027 GDPR consent UI has historical data to display (REQ-20.2, REQ-20.3).
4. User-facing strings are i18n-wrapped from day one (REQ-20.7); date / time / number formatting is locale-aware (REQ-20.8); CSS uses logical properties for RTL safety (REQ-20.9); locale + timezone fields exist at organization and user levels (REQ-20.10).

**Priority:** Must · **Effort:** L · **Depends on:** REQ-20.1, REQ-20.2, REQ-20.3, REQ-20.4, REQ-20.5, REQ-20.6, REQ-20.7, REQ-20.8, REQ-20.9, REQ-20.10

#### REQ-22.5 — Platform maintainability and verifiability
**Story:** As a customer organization, I need the portal architecture to be maintainable and verifiable so that ABMRC can ship updates and bug fixes safely without regressions, and so that QA and Regulatory can audit the platform at any time.

**Acceptance criteria:**
1. Schema changes ship with paired up/down migration scripts under CI verification (REQ-1.1).
2. Authorization is enforced through a uniform decorator pattern with CI-lint coverage (REQ-1.3).
3. The audit log is a centralized primitive used uniformly across the codebase (REQ-1.4).
4. The mobile-app authentication core is reused (not re-implemented) via a shared library (REQ-2.7).
5. The e-signature integration is provider-agnostic via an adapter interface (REQ-19.1).
6. The deployment pipeline produces deployable container images and supports single-command production rollback (REQ-1.5).

**Priority:** Must · **Effort:** L · **Depends on:** REQ-1.1, REQ-1.3, REQ-1.4, REQ-1.5, REQ-2.7, REQ-19.1

---

## 6. Cross-cutting concerns

These apply across every epic and should be folded into individual story acceptance criteria during grooming rather than tracked as standalone tickets.

### 6.1 Privacy and PHI handling
- Never log full patient names or MRNs; use IDs.
- BAA storage encryption per the Release 1.1 open question.
- All export actions write a `data_export` audit-log event.
- ABMRC drill-in is read-only and requires a justified patient-view.

### 6.2 Privacy & localization forward-compatibility
Release 1 ships en-US only and does not expose the GDPR data-subject workflows. However, every requirement in Epic E20 is a Release 1 Must — the architectural plumbing (data-subject IDs on every personal-data record, consent record store, lawful-basis tagging, residency field, i18n string wrapping, locale-aware formatting, RTL-safe CSS, locale + timezone fields) ships in Release 1 so that turning on translations and GDPR features in 2027 is a configuration change rather than a redesign.

### 6.3 Schema migration discipline
Every PR with a schema change ships paired up/down migrations and an idempotency test.

### 6.4 Time zones
Display times in the satellite location's timezone; store as UTC. Group admins viewing multi-satellite rollups see times in the rollup viewer's preferred timezone (default: their main organization's timezone).

### 6.5 Accessibility
WCAG 2.1 AA is the target. Apply throughout; one explicit gate at REQ-18.7 before GA.

---

## 7. Glossary

| Term | Definition |
|---|---|
| **Adherence** | Completed therapy sessions ÷ prescribed therapy sessions over the trailing 30 days, weighted across modalities. |
| **BAA** | Business Associate Agreement — HIPAA contract between ABMRC and customer organization governing PHI access. |
| **Capped rental** | Medicare DME rental period (13 months) after which the device converts to ownership. |
| **HME** | Home Medical Equipment provider. |
| **Modality** | The therapy type — Cough (insufflator-exsufflator) or Clear (oscillating PEP). |
| **PCF** | Peak Cough Flow — the maximum airflow generated during a cough. |
| **Region (heat map)** | A ZIP-3 area used as the geographic aggregation unit. |
| **PEP** | Positive Expiratory Pressure — the resistance Clear applies during exhalation. |
| **RBAC** | Role-Based Access Control. |
| **RT/RCP** | Respiratory Therapist / Respiratory Care Practitioner. |

---

## 8. Appendix A — Requirement summary table

A flat list of all 139 requirements with priority, effort, and **Source Doc** (which of the four documents is canonical for each REQ). REQs marked `URS` live canonically in this document; REQs marked `NFR` / `CSR` / `SAC` live canonically in the corresponding companion document but appear here for backward continuity and complete cross-document traceability.

| ID | Title | Source Doc | Priority | Effort |
|---|---|---|---|---|
| REQ-1.1 | Database schema management with migrations | NFR | Must | M |
| REQ-1.2 | Structured request logging with trace IDs | NFR | Must | M |
| REQ-1.3 | Authorization decorators (admin / user / super_admin) | SAC | Must | S |
| REQ-1.4 | Audit log primitive | SAC | Must | M |
| REQ-1.5 | Baseline deployment pipeline | NFR | Must | L |
| REQ-1.6 | Standard error handling and user-facing messages | NFR | Must | S |
| REQ-2.1 | Sign-in via one-time passcode (Email or Mobile) | URS | Must | M |
| REQ-2.2 | Sign-in via Google or Apple SSO | URS | Must | M |
| REQ-2.3 | First-time account creation upon invitation acceptance | URS | Must | M |
| REQ-2.4 | Session management with persistence, revocation, forced logout | URS | Must | M |
| REQ-2.5 | Biometric authentication for return sessions | URS | Should | M |
| REQ-2.6 | Unified user profile across authentication methods | URS | Must | M |
| REQ-2.7 | Shared authentication core across mobile and portal | SAC | Must | L |
| REQ-3.1 | Multi-tenant data isolation | URS | Must | L |
| REQ-3.2 | Create new customer organization (ABMRC) | URS | Must | M |
| REQ-3.3 | BAA storage and lifecycle | URS | Must | L |
| REQ-3.4 | Suspend, activate, and revoke organizations | URS | Must | S |
| REQ-3.5 | Provision satellite locations | URS | Must | S |
| REQ-3.6 | Edit organization settings | URS | Must | S |
| REQ-3.7 | Default assignee for inbound engagement | URS | Should | S |
| REQ-3.8 | Public self-service signup form | URS | Must | S |
| REQ-3.9 | Signup request review and approval (ABMRC) | URS | Must | M |
| REQ-3.8a | Public signup intake API for marketing-site integration | SAC | Must | S |
| REQ-4.1 | Invite a new user | URS | Must | S |
| REQ-4.2 | Edit user profile and role | URS | Must | S |
| REQ-4.3 | Deactivate and reactivate users | URS | Must | S |
| REQ-4.4 | Per-user notification channel preference | URS | Must | S |
| REQ-4.5 | RSS / news feed widget configuration | URS | Should | S |
| REQ-5.1 | Create a new patient record | URS | Must | S |
| REQ-5.2 | Edit patient demographics | URS | Must | S |
| REQ-5.3 | Transfer patient between satellites | URS | Should | M |
| REQ-5.4 | Display mobile-app pairing status | URS | Must | S |
| REQ-5.5 | Mark patient discharged or inactive | URS | Must | M |
| REQ-5.6 | Patients list with filtering and sort | URS | Must | M |
| REQ-6.1 | Manage prescription per modality | URS | Must | M |
| REQ-6.2 | Manage patient insurance coverage | URS | Must | S |
| REQ-6.4 | Patient clinical history | URS | Should | M |
| REQ-7.1 | Add a device to the fleet via mobile barcode scan | URS | Must | M |
| REQ-7.1a | Mobile barcode/QR scan SDK and device-intake API | SAC | Must | M |
| REQ-7.2 | Assign a device to a patient | URS | Must | S |
| REQ-7.3 | Return or retire a device | URS | Must | S |
| REQ-7.4 | Device telemetry "last contacted" view | URS | Should | S |
| REQ-7.5 | Firmware version distribution view | URS | Should | M |
| REQ-7.6 | HME-role mobile-app access restricted to Link Device | URS | Must | M |
| REQ-7.6a | Dual-mode mobile app build with role-gated routing | SAC | Must | M |
| REQ-8.1 | Therapy session ingestion API | URS | Must | L |
| REQ-8.2 | Session detail with waveform | URS | Must | M |
| REQ-8.3 | Per-patient sessions list | URS | Must | S |
| REQ-8.4 | Vitals integration display | URS | Should | S |
| REQ-9.1 | Nightly per-modality adherence calculation | URS | Must | M |
| REQ-9.2 | Adherence chip popover | URS | Should | S |
| REQ-9.3 | Adherence comparison view (network) | URS | Should | S |
| REQ-10.1 | Alert rule editor | URS | Must | M |
| REQ-10.2 | Hourly rule evaluation engine | URS | Must | L |
| REQ-10.3 | Parent vs satellite rule policy | URS | Must | S |
| REQ-10.4 | Acknowledge, resolve, bulk action alerts | URS | Must | S |
| REQ-10.5 | Network alerts rollup | URS | Should | S |
| REQ-11.1 | Create a standalone task | URS | Must | S |
| REQ-11.2 | Spawn a task from an alert | URS | Must | S |
| REQ-11.3 | Task list with filters and bulk actions | URS | Must | S |
| REQ-11.4 | Reassign and comment on a task | URS | Must | S |
| REQ-12.1 | Two-way patient messaging | URS | Must | M |
| REQ-12.2 | Daily mood check-in capture | URS | Must | S |
| REQ-12.3 | 30/60/90-day patient surveys | URS | Must | M |
| REQ-12.4 | Unified inbox queue | URS | Must | M |
| REQ-12.5 | Engagement feature toggles | URS | Must | S |
| REQ-13.1 | Manage referring clinics | URS | Must | S |
| REQ-13.2 | Manage referring providers | URS | Must | S |
| REQ-13.3 | Per-patient referral history | URS | Must | S |
| REQ-13.4 | Clinic productivity report | URS | Should | S |
| REQ-14.1 | Network rollup overview | URS | Must | M |
| REQ-14.2 | Heat map: geographic view | URS | Must | L |
| REQ-14.3 | Heat map: abstract lung view | URS | Must | M |
| REQ-14.4 | Heat-map metric layers | URS | Must | M |
| REQ-14.5 | Per-organization layer customization | URS | Must | S |
| REQ-14.6 | Time-binned snapshot store | URS | Must | L |
| REQ-14.7 | Heat-map drill-down to patient list | URS | Should | M |
| REQ-14.8 | ABMRC state-level map | URS | Should | M |
| REQ-15.1 | Patient therapy summary report | URS | Must | M |
| REQ-15.2 | Organization audit log | URS | Must | S |
| REQ-15.3 | Reciprocal audit (ABMRC accesses) | URS | Must | S |
| REQ-15.4 | CSV export of audit log | URS | Should | S |
| REQ-15.5 | Data retention policy and purge | NFR | Should | M |
| REQ-16.1 | ABMRC dashboard | URS | Must | S |
| REQ-16.3 | Drill-in to a customer organization | URS | Must | M |
| REQ-16.4 | Justification-required for patient view | URS | Must | M |
| REQ-16.5 | Suspend organization with reason | URS | Must | S |
| REQ-17.1 | Transactional email pipeline | NFR | Must | L |
| REQ-17.2 | SMS delivery pipeline | NFR | Must | M |
| REQ-17.3 | Notification audit log | NFR | Should | S |
| REQ-18.1 | Metrics dashboard (per-tenant) | NFR | Must | M |
| REQ-18.2 | Background job monitoring | NFR | Must | S |
| REQ-18.3 | Backup and restore drill | NFR | Must | L |
| REQ-18.4 | Tenant isolation penetration test | CSR | Must | L |
| REQ-18.5 | Performance budget and load test | NFR | Must | M |
| REQ-18.6 | Browser support matrix and smoke tests | NFR | Must | M |
| REQ-18.7 | Accessibility audit (WCAG 2.1 AA) | NFR | Must | M |
| REQ-18.13 | Form-save UX preserves user context | NFR | Should | S |
| REQ-18.8 | Verification & Validation plan and execution | URS | Must | L |
| REQ-18.9 | User Acceptance Testing with design partners | URS | Must | L |
| REQ-19.1 | E-signature provider integration | SAC | Must | L |
| REQ-19.2 | Document template management | URS | Must | M |
| REQ-19.3 | Send BAA for e-signature | URS | Must | M |
| REQ-19.4 | Upload pre-signed BAA | URS | Must | S |
| REQ-19.5 | Send patient consent for e-signature | URS | Must | M |
| REQ-19.6 | Upload pre-signed patient consent | URS | Must | S |
| REQ-19.7 | Document envelope status tracking | URS | Must | M |
| REQ-19.8 | Email a document from the portal | URS | Must | M |
| REQ-19.9 | Reminder and cancellation workflow | URS | Should | S |
| REQ-19.10 | Signature audit trail | URS | Must | S |
| REQ-20.1 | Data subject identification on personal-data records | SAC | Must | M |
| REQ-20.2 | Consent record store | SAC | Must | M |
| REQ-20.3 | Lawful-basis tagging on personal-data fields | SAC | Must | S |
| REQ-20.4 | Data residency capability (per main organization) | SAC | Must | S |
| REQ-20.5 | Right-of-access query helper | SAC | Must | M |
| REQ-20.6 | Right-of-erasure cascade plan | SAC | Must | M |
| REQ-20.7 | Internationalization string wrapping | SAC | Must | M |
| REQ-20.8 | Locale-aware date / time / number formatting | SAC | Must | S |
| REQ-20.9 | RTL-safe CSS and layout | SAC | Should | M |
| REQ-20.10 | Tenant locale and timezone fields | SAC | Must | S |
| REQ-12.6 | Patient goals display and management | URS | Must | M |
| REQ-12.7 | Mobile-app feature-gating endpoint | URS | Must | S |
| REQ-14.9 | Cross-patient comparison view | URS | Should | M |
| REQ-18.10 | Software Bill of Materials (SBOM) | CSR | Must | S |
| REQ-18.11 | CVE scanning and triage | CSR | Must | M |
| REQ-18.12 | Usability engineering per IEC 62366 | URS | Must | L |
| REQ-21.1 | Cybersecurity Risk Management Plan | CSR | Must | M |
| REQ-21.2 | Security-relevant asset identification and classification | CSR | Must | M |
| REQ-21.3 | STRIDE-based threat modeling | CSR | Must | L |
| REQ-21.4 | Vulnerability identification (SAST/DAST/dep-scan/manual review) | CSR | Must | M |
| REQ-21.5 | Cybersecurity risk estimation per Impact × Exploitability matrix | CSR | Must | M |
| REQ-21.6 | Security control implementation and residual-risk evaluation | CSR | Must | L |
| REQ-21.7 | Cybersecurity Risk Assessment and Control Document | CSR | Must | M |
| REQ-21.8 | Continuous monitoring and security update workflow | CSR | Must | M |
| REQ-21.9 | CAPTCHA on public-facing forms | CSR | Must | S |
| REQ-22.1 | Compliance & data-protection posture (umbrella) | URS | Must | L |
| REQ-22.2 | Operational reliability (umbrella) | URS | Must | L |
| REQ-22.3 | Standard-environment access (umbrella) | URS | Must | M |
| REQ-22.4 | EU and multi-locale readiness (umbrella) | URS | Must | L |
| REQ-22.5 | Platform maintainability and verifiability (umbrella) | URS | Must | L |

**Totals:** 140 requirements · Must = 117 · Should = 22 · Could = 1 · Effort: S = 64, M = 55, L = 21.

**Source-document split:**
- **URS-canonical:** 96 requirements (this document) — includes Epic E22 umbrella User Needs (5 reqs)
- **NFR-canonical:** 15 requirements (`ArcConnect_Portal_NonFunctional_Requirements.md`) — includes REQ-18.13 form-save UX preserves user context
- **CSR-canonical:** 12 requirements (`ArcConnect_Portal_Cybersecurity_Requirements.md`) — includes REQ-21.9 CAPTCHA on public-facing forms
- **SAC-canonical:** 17 requirements (`ArcConnect_Portal_Software_Architecture_Constraints.md`) — includes mobile-integration items REQ-7.1a (barcode scan SDK + intake API) and REQ-7.6a (dual-mode mobile build with role-gated routing), and REQ-3.8a (public signup intake API for marketing-site integration)
- **Catalog total:** 140 requirements across 22 epics

---

## 9. Appendix B — Change log

| Version | Date | Author | Notes |
|---|---|---|---|
| **2.5 draft** | 2026-05-08 | R&D | **Operator-editable group-admin invite on signup approval.** Closes a real gap surfaced during the demo: the prior `super_signup_approve` flow did not actually create an `org_invitations` row at all on approval, so an approved customer org had no group admin to accept the invite. Fix is twofold — (1) the approve handler now creates the invitation row with a 14-day token at the moment of approval, and (2) the operator can edit the group-admin **email**, **first name**, and **last name** on the approve form before submitting (defaults: submitter email + parsed submitter name). Common case: the submitter was a sales / IT / office contact, not the actual operational admin, and forcing the invite to the submitter would land it on the wrong person. New **REQ-3.9 AC-10** codifies the editable-fields behavior, default values, validation, and audit-log override note. **REQ-3.2 AC-4** updated to point at AC-10. Headcount unchanged: 140 reqs (96 URS / 15 NFR / 12 CSR / 17 SAC) — REQ-3.9 grows from 9 ACs to 10. |
| **2.4 draft** | 2026-05-08 | R&D | **Audience-specific terminology + all-time tile semantics codified.** Adds two acceptance criteria to **REQ-3.9** (Signup request review and approval). New AC-8 codifies the deliberate two-audience terminology split: the public-facing form (REQ-3.8) carries "Sign up your organization" branding for the prospective HME, while the ABMRC operator surfaces (review queue, detail page, dashboard count badge) say "Pending Requests" / "request". Internal identifiers (`signup_requests` table, `/super/signups` routes) keep "signup" jargon — the rename is user-facing-copy only. New AC-9 codifies that aggregate count tiles / badges on operator surfaces use all-time totals across the lifetime of the system, not counts derived from a windowed list (the prior implementation derived Approved/Rejected from a 25-row cap, which silently broke once the queue grew past 25 closed requests). No SRS changes — SR-3.9.x stories already cover the underlying behaviors. Headcount unchanged: 140 reqs (96 URS / 15 NFR / 12 CSR / 17 SAC). |
| **2.3 draft** | 2026-05-08 | R&D | **Heat-map dashboard integration codified.** Adds two acceptance criteria to REQ-14.1 (Network rollup overview): the heat map is embedded directly on the network rollup dashboard as a full-width card; the Map / Lung selector is exposed at the dashboard level via prominent pill buttons (not buried inside the embedded view). Adds three ACs to REQ-14.2 (Heat map: geographic view): default initial state is full continental US (zoomed out, no auto-fit on load); auto-fit-to-data is on-demand only via the Fit zoom-control button; user-applied zoom is preserved across layer-switch interactions. Companion **NFR REQ-18.13** added (Form-save UX preserves user context, Should, S) — codifies the section-anchor-on-redirect pattern (e.g., `/settings#heatmap-layers`) so post-save navigation lands the user back where they were working. Headcount: 140 reqs (was 139) · 96 URS-canonical (unchanged) · 15 NFR (was 14). |
| **2.2 draft** | 2026-05-07 | R&D | **Self-service signup hardening: CAPTCHA, email templates, marketing-site API.** Three additions to fully productionize the v2.1 self-service signup work. **REQ-3.8** gains AC-7 (CAPTCHA on the public form, primary anti-bot control alongside the existing honeypot + rate-limiter), AC-8 (ABMRC notification email template — subject, body fields, sender address), and AC-9 (marketing-site integration via SAC REQ-3.8a). **REQ-3.9** gains AC-7 (templated submitter emails for Approve / Reject / Request-more-info — subject lines, body content, omission of free-text rejection notes from outbound mail). **New SAC REQ-3.8a** — public signup intake API (`POST /api/v1/signup`) is the canonical contract; the in-portal HTML form becomes a thin client of the same endpoint. CORS allow-list per environment, shared server-side validator, no auth required, no PHI in response. **New CSR REQ-21.9** — CAPTCHA on public-facing forms (hCaptcha as Release 1 provider, encapsulated behind a `CaptchaProvider` adapter, applied to signup form + future unauthenticated forms). Headcount: 139 total reqs (was 137) · 96 URS-canonical (unchanged) · 12 CSR-canonical (was 11) · 17 SAC-canonical (was 16). |
| **2.1 draft** | 2026-05-07 | R&D | **Public self-service signup added.** New **REQ-3.8** (Public self-service signup form, Must, S) — public unauthenticated form on the Arc Connect website that collects NPI, organization name, address, submitter name + email; rate-limited by source IP; honeypot anti-bot; submission creates a `signup_request` with status `pending_review` and emails ABMRC operations. New **REQ-3.9** (Signup request review and approval workflow, Must, M) — ABMRC review queue with Approve / Reject (structured reason) / Request-more-info actions; approval auto-creates the customer main org per REQ-3.2 (operator only attaches BAA PDF); full audit trail; signup requests retained indefinitely. **REQ-3.2 updated** to note the dual onboarding paths (direct entry by ABMRC, or approval of a self-service signup). **REQ-16.1 updated** with a pending-signups count badge on the ABMRC dashboard. Headcount: 137 total reqs (was 135) · 96 URS-canonical (was 94). Companion changes pending in SRS (SR-3.8.x, SR-3.9.x), Sprint Plan (REQ-3.8 → S4, REQ-3.9 → S5), and Crossreference. Portal prototype updated with `signup_requests` table + public `/signup` form + ABMRC review routes. |
| **2.0 draft** | 2026-05-07 | R&D | **Consolidated rewrite.** Squashed fourteen v1.x revisions (v1.0 through v1.13) into a single coherent baseline. The full revision narrative is preserved verbatim in §10 Appendix C — historical revisions for audit and traceability. Substantive changes from the v1.13 draft: §0 "v1.5 split notice" merged into §1 Document overview as a clean introduction to the four-document set; §3.3 Won't-do entries normalized (historical "v1.8" / "v1.13" annotations dropped — those facts are in Appendix C); §4 Implementation phasing rewritten to lead with the Release 1 / 1.1 / 1.2 / 1.3 release train and demote the W1-W7 internal-wave structure to a sub-section; epic stubs (E1, E17, E20, E21) "Status (v1.7)" annotations replaced with concise "Cross-reference stub" framing; misc. polish to opening paragraphs of §1.1, §1.2, Appendix A footer. **No requirement scope changes** — every REQ-X.Y body is unchanged from v1.13. The catalog remains 135 requirements (94 URS + 14 NFR + 11 CSR + 16 SAC) across 22 epics; 467 SR Stories in the SRS companion. |

---

## 10. Appendix C — Historical revisions (v1.0 → v1.13)

The fourteen v1.x revisions below are preserved verbatim for audit traceability. All current scope, terminology, and requirement bodies are described in the body of this document; the entries below describe how the document evolved to reach its current state.

| Version | Date | Author | Notes |
|---|---|---|---|
| 1.0 draft | 2026-05-02 | R&D | Initial URS draft. |
| 1.1 draft | 2026-05-02 | R&D | Added Epic E19 (Document Signing & Delivery, 10 requirements) and Epic E20 (Privacy & Localization Forward-Compatibility, 10 requirements). Revised LD-7 to allow both e-signature and upload paths. Updated REQ-3.3 and REQ-7.2 accordingly. Updated out-of-scope table to clarify GDPR features and translations are deferred to 2027 but architecturally supported. |
| 1.2 draft | 2026-05-02 | R&D | Added LD-9 collapsing the Release 1 role enum to `super_admin` / `admin` / `user`. Granular RBAC framework deferred to Release 2. Rewrote §2.3 role glossary, REQ-1.3 (authorization decorators), REQ-4.1 (invite user → admin/user binary), REQ-4.2 (edit user → admin/user toggle), REQ-2.6 (SAML attribute mapping → admin flag), REQ-10.1 (alert rule notification target → admins_only / all_users). Added Release 2 RBAC entry to the Won't-do table. |
| 1.3 draft | 2026-05-02 | R&D | Captured mobile-app auth reuse approach: added REQ-2.7 (port and adapt mobile-app auth core, M) and updated E2 epic mission. Reduced REQ-2.1 effort M → S and REQ-2.4 effort M → S to reflect reuse. Added REQ-18.8 (V&V plan and execution, L, Must) and REQ-18.9 (UAT with design partners, L, Must) to E18. Totals now 115 requirements (was 112). |
| 1.4 draft | 2026-05-03 | R&D | Audit-driven additions to close prototype-feature gaps and plan.pdf-deliverable gaps. New: REQ-12.6 (patient goals, M, Must), REQ-12.7 (mobile feature-gating API, S, Must), REQ-14.9 (cross-patient comparison view, M, Should), REQ-18.10 (SBOM, S, Must), REQ-18.11 (CVE scanning + triage, M, Must), REQ-18.12 (Usability per IEC 62366, L, Must). New Epic E21 Cybersecurity Risk Management with 8 requirements (REQ-21.1 through REQ-21.8) covering Cybersecurity Risk Management Plan, asset identification and classification, STRIDE threat modeling, vulnerability identification, risk estimation per QS00-62567370-14371 Appendix A matrix, security control implementation, Cybersecurity Risk Assessment and Control Document, and continuous monitoring. Acceptance-criteria refinements added to REQ-8.3 (30-day daily session calendar grid), REQ-9.2 (patient-journey strip and chip JSON endpoint), REQ-14.4 (user-visible copy: "region" not "ZIP-3 region"; "this month" not "in bin"; "Patient survey score" not "PRO"). Totals now 129 requirements (was 115). |
| 1.5 draft | 2026-05-04 | R&D | **Four-document split per Option B.** ~36 requirements previously written in engineer/architect/operations voice were extracted from this URS into three companion documents to satisfy QS00-62567370-14371 §8.10's expectation of separate Phase 2 deliverables and to keep this URS strictly user/stakeholder-voice per §8.4.2.1 (Rev 1.1). New companion documents: `ArcConnect_Portal_NonFunctional_Requirements.md` v1.0 (14 reqs), `ArcConnect_Portal_Cybersecurity_Requirements.md` v1.0 (11 reqs), `ArcConnect_Portal_Software_Architecture_Constraints.md` v1.0 (14 reqs). REQ-X.Y identifiers preserved across the split — same IDs now live canonically in their respective companion document, but appear in this URS body for backward continuity and reference resolution. Source Doc column added to Appendix A. URS-canonical headcount: 90 reqs. Total catalog headcount unchanged: 129 reqs. v0 (split notice) section added to top of document. |
| 1.6 draft | 2026-05-04 | R&D | **Added Epic E22 — Cross-Cutting Strategic Needs (5 umbrella User Needs).** New URS-22.1 (Compliance & data-protection posture), URS-22.2 (Operational reliability), URS-22.3 (Standard-environment access), URS-22.4 (EU and multi-locale readiness), URS-22.5 (Platform maintainability and verifiability). These are stakeholder-voiced umbrellas that NFR / CSR / SAC items trace to as parents, satisfying IEC 62304 cradle-to-grave traceability without forcing artificial parents. Companion `Parent User Need:` field added to every NFR / CSR / SAC requirement (see those documents v1.1). REQ-4.5 RSS / news feed widget brought into Release 1: priority changed Could → Should, scheduled for Sprint 18. Totals: 134 requirements (was 129) · 95 URS-canonical · 14 NFR · 11 CSR · 14 SAC. |
| 1.7 draft | 2026-05-04 | R&D | **URS body slimmed to URS-canonical only.** Removed the 39 non-URS-canonical REQ bodies from §5 (they continue to live in their canonical companion documents — NFR v1.1, CSR v1.1, SAC v1.1). Empty epics replaced with cross-reference stubs: E1 Platform Foundations (NFR + SAC), E17 Notifications Infrastructure (NFR), E20 Privacy & Localization Forward-Compatibility (SAC), E21 Cybersecurity Risk Management (CSR). Mixed epics (E2, E15, E18, E19) had only their non-URS REQ blocks removed; URS-canonical content unchanged. Appendix A inventory table preserves all 134 REQs across the four documents with Source Doc resolution. URS body REQ count: 134 → 95 (URS-canonical only). The URS now reads cleanly as a stakeholder/user-voice document. |
| 1.13 draft | 2026-05-07 | R&D | **Two scope corrections: BAAs do not expire, and capped-rental tracking is out of scope.** **REQ-3.3 rewritten** end-to-end (was "BAA storage and expiry enforcement"; now "BAA storage and lifecycle"). New BAA model: every BAA carries a `status` (`active` / `superseded` / `terminated`); BAAs do not have an expiration date — they remain in force from `effective_from` until replaced (status → `superseded`) or the business relationship ends (status → `terminated`). At most one `active` BAA per customer at any time; uploading a new BAA atomically supersedes the prior one. ABMRC drill-in is gated on the presence of an `active` BAA, not on "unexpired" BAA. **REQ-16.2 (BAA expiry warning emails) removed** entirely — no longer applicable. Dependent acceptance criteria updated: REQ-3.4 suspend reason ("BAA expired" → "BAA terminated"), REQ-14.8 state-map exclusion (excludes orgs with no active BAA), REQ-16.1 dashboard (BAA expiry indicator → BAA status; "expiring within 30/60/90 days" filter → "no active BAA" filter), REQ-19.4 upload form (removes `expires_on` field). New Won't-do entry codifies BAA expiry as out-of-scope. **REQ-6.3 (Capped-rental window tracking) removed** entirely. Capped-rental tracking lives in the customer's billing/DME platform (e.g., Brightree); it is not a portal concern. URS §1 narrative + Epic E6 mission updated to remove "capped-rental"; new Won't-do entry. Companion changes pending in SRS (SR-3.3.x rewrite + SR-16.2.x removal + SR-6.3.x removal + SR-14.4.1 layer-list edit + dependent SR fixes), Sprint Plan (Sprint 7 retitle + drop REQ-6.3; Sprint 13 drop REQ-16.2), Crossreference (master-table row removals), Session_Handover (resolves Open Question #6: BAAs do not expire). Headcount: 135 total reqs (was 137) · 94 URS-canonical (was 96). |
| 1.12 draft | 2026-05-07 | R&D | **LD-6 reworded for phased document-signing delivery.** Was: "Document signing: both flows supported in Release 1." Now: Both upload AND e-signature flows are required by GA of Release 1.1; **Release 1 ships upload-as-PDF only**; e-signature lands in Release 1.1 (Epic E19). REQ-3.3 (BAA storage) and REQ-7.2 (assign device with consent) acceptance criteria describe the end-state both-paths support; the Sprint Plan owns the timing. Rationale: lets Release 1 ship without the DocuSign/Adobe procurement decision and ~3 sprints of e-sig provider integration risk gating GA. Companion changes in Sprint Plan v1.11 (release-train reshape) and Crossreference v1.7 (master table gains Release column; ~30 REQs deferred to R1.1/R1.2/R1.3). No URS REQ scope changes — only LD-6 wording. |
| 1.11 draft | 2026-05-07 | R&D | **Terminology rename: product-scope `v1` / `v2` / `v1.1` → `Release 1` / `Release 2` / `Release 1.1`.** Mechanical rename across this URS plus all companion docs (NFR, CSR, SAC, SRS, Sprint Plan, Crossreference) and the R&D deck builder. Document versions (URS v1.11, SAC v1.5, etc.), API paths (`/api/v1/...`), `Rev N.M` references, and the mobile-app version (`v1.1.6`) are deliberately unchanged — those remain "v"-prefixed because they are document or system versions, not product releases. The "Wave" concept (W1-W7 in the Sprint Plan) is also unchanged — Waves are internal sprint groupings; Releases are customer-facing ships. The original product release was internally called v1; in customer-facing communications and steering decks it is now Release 1. The URS `Open question (v1.1)` becomes `Open question (Release 1.1)` — a future point release, not the URS document version v1.1. No content / scope / acceptance-criteria changes in this revision; only terminology. |
| 1.10 draft | 2026-05-07 | R&D | **LD-6 (Therapy summary report: no DMEPOS disclaimer) removed.** The decision was determined to not warrant pinning as a locked product decision — the therapy summary report is a clinical document, not a billing/supplier-compliance document, and that distinction can be addressed in REQ-15.1's design without a steering-level lock. **Subsequent locked decisions renumbered:** former LD-7 (document signing dual flows) → LD-6; former LD-8 (notifications SMS+email) → LD-7; former LD-9 (minimal role model) → LD-8; former LD-10 (mobile-only device intake, added in v1.9) → LD-9. All current "Per LD-N" references updated in this URS body, and in the SRS, SAC, Sprint Plan, and Crossreference companion documents (see those documents' aligned change-log entries). REQ-15.1 acceptance criteria reduced from 5 to 4: AC-4 "No DMEPOS disclaimer per LD-6" removed; former AC-5 (audit-log event) renumbered to AC-4. **Earlier change-log entries below intentionally retain the LD numbering as it existed at the time of each revision** — this preserves the historical record. To resolve any prior LD-N reference, subtract 1 from any number ≥ 7. **Appendix A bookkeeping fixes (carried over from v1.9 omissions):** REQ-7.1a + REQ-7.6a SAC rows added to the Appendix A inventory; SAC-canonical count corrected 14 → 16; URS-canonical count corrected 95 → 96; catalog-total corrected to 137 (was reported 134 / 135 in earlier entries — the v1.9 SAC additions weren't reflected in the running totals). REQ-1.3, REQ-2.7, and REQ-3.3 row text refreshed to match the canonical titles in their source documents (REQ-1.3 "Authorization decorators (admin/user/super_admin)" + effort S; REQ-2.7 "Shared authentication core across mobile and portal" + effort L; REQ-3.3 "BAA storage and expiry enforcement"). |
| 1.9 draft | 2026-04-28 | R&D | **Device intake reworked: mobile barcode-scan only; HME mobile-app role restricted to Link-Device.** New LD-10 codifies that devices are added to the portal exclusively via the Arc Connect mobile app's "Link a device" scan flow — no manual "Add device" form exists in the portal. **REQ-7.1** rewritten end-to-end (was "Register a device" by typed serial; now "Add a device to the fleet via mobile barcode scan", default `status='unassigned'`, idempotent re-scan, no manual override). Effort lifted S → M (mobile barcode SDK integration). **REQ-7.6 added** — HME-role users in the mobile app see only the Link-Device screen; all patient-facing surfaces (therapy sessions, mood, surveys, inbox, goals, education) are hidden and the corresponding APIs reject HME tokens. ABMRC `super_admin` is excluded from the mobile app entirely. Won't-do table adds two explicit out-of-scope entries: manual portal "Add device" form, and patient-facing features in the HME mobile experience. Companion changes pending in SAC (mobile barcode SDK + role-gated dual-mode app), Sprint Plan (Sprint 8 cards updated, REQ-7.6 added to W3), Crossreference, and SRS — see those documents' v1.x bumps. Headcount: 135 reqs total (was 134) · 96 URS-canonical (was 95). |
| 1.8 draft | 2026-05-07 | R&D | **Epic E2 rewritten — passwordless authentication.** Per product correction, Arc Connect uses OTP + Google/Apple SSO + biometric authentication for all users (mobile patients, portal HME staff, and ABMRC super-admin operators uniformly). Email + password authentication has never been the Release 1 approach; the prior REQ-2.x set was based on an incorrect assumption. **REQ-2.1** rewritten as OTP-based sign-in (email or mobile, 6-digit code, 5-minute validity, 60-second resend cooldown). **REQ-2.2** rewritten as Google/Apple SSO (was self-service password reset — no longer needed). **REQ-2.3** rewritten as invitation acceptance via OTP/SSO (was password set). **REQ-2.4** expanded to cover session persistence, revocation, forced logout, and platform-specific token storage (Keystore/Secure Enclave/HttpOnly cookies); priority lifted Should → Must. **REQ-2.5** rewritten as biometric authentication for return sessions (was TOTP MFA — biometric replaces it). **REQ-2.6** rewritten as unified-user-profile across auth methods (was SAML — removed; SAML is not in Release 1 and is not on the post-Release 1 backlog). LD-5 rewritten as OTP rate-limit policy. Won't-do table updated with three new entries (email+password auth, TOTP MFA, SAML 2.0 SSO) explicitly out-of-scope. Companion changes pending in NFR / CSR / SAC / SRS / Sprint Plan / Crossreference / R&D deck — see those documents' v1.x bumps. Headcount and totals unchanged: 134 reqs total, 95 URS-canonical. |
