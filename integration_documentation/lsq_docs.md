# Consolidating LeadSquared Technical Documentation into a Single Markdown Reference for Portal Integrations

## Executive summary

LeadSquared’s public technical documentation is already fairly modular and consistent: most REST endpoints document an **API URL (including method + path)**, **headers/auth**, **JSON request body**, **response**, and **HTTP response codes**, and the overall platform uses **v2** base URLs with **JSON** payloads and a strict **UTC DateTime format (YYYY-MM-DD HH:MM:SS)**. citeturn37view0

The fastest way to “capture everything into one Markdown file” (and keep it maintainable) is to treat the official docs as **canonical** and produce a **single, generated Markdown artifact** from: (a) the LeadSquared API docs site (for narrative guidance and examples), plus (b) the official **Postman** collections (for completeness and change detection). LeadSquared explicitly recommends forking its Postman collections and using Postman’s “watch original collection” + “Pull Changes” to stay current. citeturn35view2turn35view0

This report provides:
- A rigorous **capture strategy** and a portal-focused information architecture (including a complete ToC for the single .md file).
- Cross-cutting behaviors your portal must encode: **region-specific hosts**, **API-key auth**, **rate limits**, **error bodies**, **pagination**, and **logging** recommendations. citeturn20view0turn41search9turn42view0turn42view1turn30view0  
- Fully specified (“portal-critical”) endpoint writeups for **Portal APIs**, **Widgets**, **Webhooks**, and the most common **Lead / Metadata / Search** endpoints, with request/response examples grounded in the official docs. citeturn15view0turn15view1turn45view3turn17view0turn45view5turn44view6turn45view7turn44view8turn44view9turn44view10turn12view0turn12view1turn13search0turn39view1turn32view0turn30view0
- A final **single Markdown file body** you can copy into `leadsquared-portal-integration.md`. The file is designed to be used as the source for a documentation portal and as the base “spec” for an integration layer.

Important practicality note: the LeadSquared surface area is very large (hundreds of endpoints across Sales CRM, Service CRM, Async, Webhooks, Lapps, Batch Jobs, Apps Marketplace, etc.). The report therefore emphasizes a **“single-file, generated doc”** approach so you can include *every endpoint* in the single .md without relying on a manual, error-prone transcription process. LeadSquared’s own guidance to use Postman collections + “Pull Changes” strongly supports this approach as the sustainable way to track additions and breaking changes. citeturn35view0turn35view2turn37view0

## Source map and capture strategy

The user-provided starting point (and the canonical baseline) is the LeadSquared API docs site. The **Overview** page establishes the platform-level rules: REST semantics, JSON payloads, v2 versioning, method constraints (GET/POST), and UTC DateTime format. citeturn37view0

A “complete capture” effort should prioritize, in order:

**Primary (official)**
- LeadSquared API Docs (`apidocs.leadsquared.com`) for:
  - per-endpoint canonical “API URL” blocks, request/response examples, and response-code lists
  - narrative guidance (host selection, auth, error handling, rate limits, webhooks best practices, portal workflows) citeturn37view0turn20view0turn41search9turn42view1turn42view0turn12view2turn18search2
- Official Postman public collections (LeadSquared’s verified workspace) for:
  - a structured, browsable endpoint inventory (good completeness signal)
  - update notifications (“watch original collection”) and fast synchronization (“Pull Changes”) for change detection citeturn27view0turn35view2turn35view0

**Secondary (still high-quality)**
- LeadSquared Help Center posts that explain important historical version/auth changes (e.g., the move to v2 with accessKey/secretKey and deprecation of Auth-Token). citeturn33view0
- Official GitHub samples (e.g., `LeadSquared/lead-api-php`) for operational notes (metadata endpoint usage, UTC/GMT datetime, etc.). citeturn25view0

### Recommended capture pipeline

A portal-ready single markdown file should be **generated** from structured extraction (vs. handwritten). The docs are consistent enough to parse:

1. **Enumerate pages / endpoints**
   - Use the doc site’s global navigation structure (the left-hand table of contents, visible on many pages) as the canonical list of endpoint pages spanning Sales CRM, Async, Portal, Service CRM, and developer tools. citeturn30view0turn36view0  
   - Cross-check against official Postman collections as a completeness guardrail. citeturn27view0turn28view0

2. **Extract each endpoint’s structured fields**
   - For most endpoint pages, extract: method + URL (the “API URL”), headers/auth notes, JSON body example, request parameter tables, response examples, and HTTP response code table. (These appear with consistent headings: “API URL”, “Request”, “Request Parameters”, “Response”, “HTTP Response Codes”.) citeturn39view1turn32view0turn12view0turn17view0

3. **Normalize cross-cutting behaviors once**
   - Put host selection, auth mechanisms, standard errors, pagination conventions, and rate limits into global sections, and have per-endpoint sections reference them (to avoid duplication and to keep the single file readable). The official docs discuss these topics centrally. citeturn20view0turn41search9turn42view1turn42view0turn30view0

4. **Add “portal integration” overlays**
   - Add derived integration workflows (registration → sign-in → AuthKey usage; lead capture → webhook eventing; retry and backoff; async ingestion). These workflows are explicitly described across Portal API, Lead Capture notes, Webhooks best practices, and Async API. citeturn18search2turn17view0turn39view1turn12view2turn42view2

5. **Change detection and regeneration**
   - Track upstream changes via the Postman approach LeadSquared recommends: fork collection, “watch original collection”, and periodically “Pull Changes”. citeturn35view2turn35view0  
   - Re-run the generator and produce a new single .md with a changelog section.

## Platform conventions relevant to a portal integration

### Versioning, payload format, and methods

- LeadSquared APIs are organized around REST and use **JSON** for request/response bodies, including errors. citeturn37view0  
- The platform releases new versions when it makes backwards-incompatible changes; the current version is **v2**, so base URLs look like `https://<your-api-host>/v2/`. citeturn37view0  
- LeadSquared supports **only GET and POST**. POST is used not just for create/update but also in cases like advanced searches. citeturn37view0  
- DateTime format: **UTC (YYYY-MM-DD HH:MM:SS)**. citeturn37view0turn25view0

### Region-specific API hosts and host discovery

Sales CRM v2 host depends on account region; official list includes:
- Singapore: `https://api.leadsquared.com/v2/`
- United States: `https://api-us11.leadsquared.com/v2/`
- India (Mumbai): `https://api-in21.leadsquared.com/v2/`
- India (Hyderabad): `https://api-in22.leadsquared.com/v2/`
- Middle East: `https://api-me61.leadsquared.com/v2/`
- Ireland: `https://api-ir31.leadsquared.com/v2/`
- Canada: `https://api-ca12.leadsquared.com/v2/` citeturn20view0

If you use the wrong host, you can receive **401 Unauthorized**, and the error message may indicate the correct host to use. citeturn20view0

Host discovery can also be automated: the **Authenticate a User** endpoint returns region-specific URLs in `LSQCommonServiceURLs` (including API host and web app host), and importantly, LeadSquared states this call won’t fail even if you use a non-region-specific host—so you can use it to learn the correct host. citeturn43view0

Portal API hosts (Portals + Widgets) are separate and region-dependent as well; the official Postman documentation lists:
- Singapore: `https://portalapi.leadsquared.com/`
- United States: `https://portalapi-us11.leadsquared.com/`
- India (Mumbai): `https://portalapi-in21.leadsquared.com/`
- India (Hyderabad): `https://portalapi-in22.leadsquared.com/`
- Ireland: `https://portalapi-ir31.leadsquared.com/`
- Canada: `https://portalapi-ca12.leadsquared.com/` citeturn27view0

### Authentication models, tokens, and security guidance

**Sales CRM v2 API keys**
- Every API call requires `accessKey` and `secretKey`; you can pass them:
  1) in the query string, or  
  2) as headers: `x-LSQ-AccessKey` and `x-LSQ-SecretKey` (recommended for better security). citeturn41search9
- Keys are user-specific and carry privileges; do not expose secret keys in client-side code or public contexts; requests must be made over **HTTPS**. citeturn41search9
- If the user is deactivated, their keys are deactivated and calls will fail; LeadSquared recommends using Admin keys to avoid role restrictions. citeturn41search9

**Portal API tokens**
Portal API uses a layered token model:
- `PublicAuthKey`: obtained via **Get Public Auth Key**; does **not expire** and must be passed as `Authorization` header for Register and sign-in / password reset flows. citeturn15view0
- `RegisterToken`: obtained via **Get Portal Registration Token**; does **not expire** and is passed as `x-lsq-registertoken`. citeturn15view1
- `PortalId`: passed as `x-lsq-portalid` to scope auth actions to a portal. citeturn17view0turn19view0
- `AuthKey` (private auth key): returned by **Sign In with Password**; valid for **4 hours**, and used in authenticated endpoints like Change Password and Sign Out. citeturn17view0turn14search6turn14search12

**Async API auth**
Async APIs add an additional auth requirement: some Async endpoints require you to pass `x-api-key` in the header (see the Async section and individual metrics endpoints). citeturn41search18

**OAuth**
The primary LeadSquared APIs described here use API keys and LeadSquared-issued tokens rather than OAuth flows. The documentation set provided (Sales CRM v2 + Portals + Webhooks + Async + developer tools) centers on these mechanisms. citeturn41search9turn15view0turn17view0turn42view2  
If your integration also connects to *third-party* services (e.g., external identity providers, messaging, or document providers) you may still use OAuth for those external services; treat OAuth design as “integration-specific” rather than “LeadSquared API required” (and implement to the external provider’s spec).

### Errors, status codes, and logging

LeadSquared centrally defines:
- **200 OK** for successful calls  
- **401 Unauthorized** for invalid credentials  
- **400 Bad Request** for invalid request structure/content-type  
- **404 Not Found** for wrong API signature  
- **500 Internal Server Error** with a JSON error body containing `Status`, `ExceptionType`, and `ExceptionMessage` citeturn42view1

Example error body: `MXMandatoryAttributeMissingException` with message about a mandatory parameter. citeturn42view1

LeadSquared strongly recommends logging API calls and responses (stripping keys) and notes you can view API logs in the LeadSquared UI under API logs. citeturn42view1

### Rate limits and backoff strategy

Plan-based limits (central, official):
- **Pro plan**: 10,000 calls/day (with additional per-user daily calls, up to max 250k/day); **10 calls every 5 seconds**; Bulk APIs: **5 calls every 5 seconds**.
- **Super plan**: 100,000 calls/day (with additional per-user daily calls, up to max 1M/day); **20 calls every 5 seconds**; Bulk APIs: **10 calls every 5 seconds**. citeturn42view0

Some endpoints explicitly document a **429 Too Many Requests** response with message like “API calls exceeded the limit of 25 in 5 second(s)”. citeturn17view0turn43view0  
In a portal integration, implement both:
- **client-side throttling** (token bucket / leaky bucket per tenant + per integration key)
- **retry with jittered exponential backoff** on 429 and transient 5xx, while respecting LeadSquared’s guidance to reduce unnecessary calls and use bulk endpoints. citeturn42view0turn42view1

Async API rate limits differ:
- Async APIs are described as **free from rate limits** (the v2 rate limits do not apply), though processing is internally capacity-bounded and spikes can create backlog. citeturn41search13

### Pagination conventions

LeadSquared uses page-based pagination in multiple APIs via:
- `Paging.PageIndex` and `Paging.PageSize`  
- `PageSize` maximum documented as **1,000** in Search Leads by Criteria. citeturn30view0

Your portal’s “API Explorer” and your integration SDK should treat these as the standardized pagination mechanism for “retrieve/search” endpoints.

## Portal, webhooks, and core lead APIs

This section focuses on the endpoints most directly relevant to building a portal that integrates with LeadSquared: Portal Authentication flows, Widgets, Webhooks, and core Lead ingestion and metadata.

### Portal auth and session flows

The Portal API’s purpose is explicitly to provide the core functionality required to build portals for capturing leads (registration, sign-in, forgot/change/reset password), alongside exporting forms for data capture. citeturn18search2

Key session facts you must encode:
- `PublicAuthKey` does not expire. citeturn15view0
- `RegisterToken` does not expire. citeturn15view1
- `AuthKey` returned by sign-in is a private auth key valid for **4 hours** and used for session-authenticated actions (e.g., Change Password). citeturn17view0turn14search6

#### Mermaid flowchart for portal registration and sign-in

```mermaid
flowchart TD
  A[Admin / Backend] --> B[Get Portal Host by region]
  B --> C[GET /api/Access/PublicToken]
  B --> D[GET /api/Access/GetRegisterToken]
  C --> E[PublicAuthKey]
  D --> F[RegisterToken]

  E --> G[Client/Portal]
  F --> G

  G --> H[POST /api/Authentication/v2/Register]
  H --> I[LeadId]

  G --> J[POST /api/Authentication/v2/Signin (password)]
  J --> K[AuthKey + LeadId]

  K --> L[POST /api/Settings/v2/ChangePassword]
  K --> M[POST /api/Settings/V2/SignOut]

  G --> N[POST /api/Authentication/v2/SigninOTP/Get]
  N --> O[Code + FieldContent]
  G --> P[POST /api/Authentication/v2/Signin (OTP)]
  O --> P
  P --> K
```

### Webhooks

Webhooks are described as user-defined HTTP callbacks triggered on specific events, used for server-to-server communication for integrating external applications with LeadSquared. citeturn12view3

Implementation requirements and operational guidance:
- Your webhook URL should support the **HTTP HEAD** method for “handshakes”. citeturn12view2
- Your webhook should always return a response, recommended JSON with `Status` and `StatusReason`. citeturn12view2
- Your webhook code should always respond with **200 OK**, even when your side encounters errors; do not return 4xx/5xx, instead return 200 with error details in JSON to avoid webhooks being disabled. citeturn12view2
- Maintain detailed logs for diagnosis. citeturn12view2

### Lead Capture and schema discovery

LeadSquared’s “Capture Leads” is positioned as a generic ingestion API that combines create/update/convert/createOrUpdate behavior to reduce duplicate-handling complexity, and LeadSquared explicitly points to Async API for more reliable lead capture. citeturn38view1turn42view2

Lead schema is dynamic (system + custom fields): the **Get Metadata** endpoint returns properties of all lead fields and is the canonical way to discover schema names for use in requests. citeturn32view0

## Final assembled Markdown file

The following is a single-file Markdown artifact you can save as `leadsquared-portal-integration.md`. It is designed to be:
- “Portal documentation” (humans can read it),
- “Integration spec” (engineers can implement against it),
- “Portal-source” (you can render it into a docs portal),
- and a “generator target” (sections are structured to be extended/auto-regenerated).

```md
# LeadSquared Portal Integration Reference (Single-File Markdown)

Last updated: 2026-03-11 (Asia/Kolkata)

This document consolidates LeadSquared technical documentation into a single portal-ready Markdown file.
Primary sources: LeadSquared API Docs + LeadSquared Public Postman Collections.

## Table of contents

- Overview
  - API style, versioning, JSON, DateTime
  - HTTP methods
- Hosts and environments
  - Sales CRM v2 API hosts by region
  - Portal API (Portals + Widgets) hosts by region
  - Host discovery via Authenticate-a-User
  - Staging / sandbox notes (Apps Marketplace)
- Authentication and security
  - Sales CRM v2 API keys (query vs headers)
  - Portal tokens (PublicAuthKey, RegisterToken, AuthKey)
  - Async API keys (x-api-key)
  - Security best practices
- Rate limits and performance
  - Plan-based rate limits
  - Bulk API limits
  - Async rate limit behavior
  - Recommended throttling/backoff patterns
- Errors and troubleshooting
  - HTTP status codes
  - Error body schema
  - Logging recommendations
  - Common failure modes (401 wrong host, inactive user keys, etc.)
- Pagination and sorting
  - PageIndex / PageSize patterns
  - Maximum PageSize rules
- Data model and workflows
  - Core entities (Lead, Activity, Opportunity, Task, Company/Account, Webhook, PortalUser, Widget)
  - Mermaid ER diagram
  - Common workflows (portal registration, lead capture, webhook sync)
- Endpoint reference
  - Global request/response conventions
  - Portal API
    - Get Public Auth Key
    - Get Portal Registration Token
    - Register
    - Sign In with Password
    - Get Sign In OTP
    - Sign In with OTP
    - Forgot Password
    - Reset Password
    - Change Password
    - Sign Out
    - Portal Auto Login – Generate Tenant Auth Key
    - Portal Auto Login – Generate Lead-Level Auth Key
  - Widgets
    - Retrieve Widgets
    - Retrieve Widget Snippet
  - Webhooks
    - Webhook Best Practices
    - Create a Webhook
    - Retrieve a Webhook
    - Update a Webhook
    - Delete a Webhook
  - Core Sales CRM v2 (portal-relevant)
    - Authenticate a User
    - Get Lead Metadata
    - Capture Leads
    - Search Leads by Criteria
- Change log and breaking-change detection
  - Versioning rules
  - Postman “watch original” and “Pull Changes”
  - Historical v2 authentication change notes
- Testing and tooling
  - Postman setup (variables, secrets)
  - Mock servers
  - Contract tests
  - Webhook test harness
- Sources (URLs)

## Overview

### API style, versioning, JSON, DateTime

- API style: REST-like resources; request/response bodies (including errors) are JSON.
- Versioning: current base version is v2; new versions ship for backwards-incompatible changes.
- DateTime: UTC `YYYY-MM-DD HH:MM:SS`.

### HTTP methods

Only GET and POST are supported. POST is also used for some searches/advanced queries.

## Hosts and environments

### Sales CRM v2 API hosts by region

- Singapore: `https://api.leadsquared.com/v2/`
- United States: `https://api-us11.leadsquared.com/v2/`
- India (Mumbai): `https://api-in21.leadsquared.com/v2/`
- India (Hyderabad): `https://api-in22.leadsquared.com/v2/`
- Middle East: `https://api-me61.leadsquared.com/v2/`
- Ireland: `https://api-ir31.leadsquared.com/v2/`
- Canada: `https://api-ca12.leadsquared.com/v2/`

Note: Using an incorrect host can produce 401 with a message indicating the correct host.

### Portal API hosts by region (Portals + Widgets)

- Singapore: `https://portalapi.leadsquared.com/`
- United States: `https://portalapi-us11.leadsquared.com/`
- India (Mumbai): `https://portalapi-in21.leadsquared.com/`
- India (Hyderabad): `https://portalapi-in22.leadsquared.com/`
- Ireland: `https://portalapi-ir31.leadsquared.com/`
- Canada: `https://portalapi-ca12.leadsquared.com/`

### Host discovery via Authenticate a User

`GET https://{host}/v2/Authentication.svc/UserByAccessKey.Get?accessKey=...&secretKey=...`

Response includes `LSQCommonServiceURLs`:
- `api`: region API domain
- `app`: region web app domain
- `tracking`, `telephony`, `analyticsapi`, etc.

Use this endpoint to:
- validate that keys belong to an active user
- discover the correct regional API host programmatically

### Staging / sandbox notes (Apps Marketplace)

For connector development, LeadSquared describes a staging environment and notes a staging URL:
- `api.lsq-staging.com`

## Authentication and security

### Sales CRM v2 API keys

Every API call requires `accessKey` and `secretKey`.

Two ways to pass keys:
1) Query string:
   - `...?accessKey=...&secretKey=...`
2) Headers (recommended):
   - `x-LSQ-AccessKey: <AccessKey>`
   - `x-LSQ-SecretKey: <SecretKey>`

Rules:
- Keys are per-user and privileged; never embed secret keys in client-side code.
- Use HTTPS only.
- Prefer Admin keys to avoid role-based restrictions.
- If a user is deactivated, their keys stop working.

### Portal tokens (PublicAuthKey, RegisterToken, AuthKey)

Portal auth uses:
- PublicAuthKey (non-expiring; used as `Authorization` header for public portal auth APIs)
- RegisterToken (non-expiring; used as `x-lsq-registertoken`)
- PortalId (used as `x-lsq-portalid`)
- AuthKey (private auth key returned on sign-in; valid ~4 hours; used as `Authorization` for authenticated portal actions)

### Async API auth

Some Async endpoints require:
- `x-api-key: <async-api-key>`

### Security best practices

- Use HTTPS and keep API keys secret.
- Prefer header-based auth over query strings.
- Strip credentials from logs (but keep correlation IDs, endpoint, status, latency).
- Rate-limit and WAF-protect your public webhook endpoints.

## Rate limits and performance

### Plan-based rate limits (Sales CRM v2)

Pro plan:
- 10,000 calls/day (plus per-user daily increments; capped)
- 10 calls / 5 seconds
- Bulk endpoints: 5 calls / 5 seconds

Super plan:
- 100,000 calls/day (plus per-user daily increments; capped)
- 20 calls / 5 seconds
- Bulk endpoints: 10 calls / 5 seconds

### Async APIs

Async APIs are described as not subject to v2 rate limits, but internal throughput is capped; spikes can cause backlog.

### Recommended throttling/backoff patterns

- Implement a per-tenant token bucket limiter at your integration gateway.
- On 429, retry with exponential backoff + jitter.
- Prefer bulk endpoints when available.

## Errors and troubleshooting

### HTTP status codes

- 200 OK: successful
- 401 Unauthorized: invalid credentials OR wrong host
- 400 Bad Request: invalid JSON or content-type
- 404 Not Found: incorrect API signature
- 429 Too Many Requests: rate limit exceeded (message includes limit window)
- 500 Internal Server Error: server-side failure; check body

### Error body schema (example)

```json
{
  "Status": "Error",
  "ExceptionType": "MXMandatoryAttributeMissingException",
  "ExceptionMessage": "'leadId' is mandatory for updating lead"
}
```

### Logging recommendations

Log:
- endpoint signature (strip keys)
- URL parameters (non-sensitive)
- request body (if not sensitive)
- response code + response body on error
Also, LeadSquared UI exposes API logs (up to 1000 at a time; filter as needed).

### Common failure modes

- 401 because of wrong API host (region mismatch)
- 401 because keys are invalid or user is inactive
- 400 because schema names don’t match (use Get Metadata)
- 429 because of per-5-second limits

## Pagination and sorting

Many search/retrieve endpoints use:
- `Paging.PageIndex` (1-based)
- `Paging.PageSize` (max 1000 in Search Leads by Criteria)
Optional:
- `Sorting.ColumnName`
- `Sorting.Direction` (often 1=descending, 0=ascending)

## Data model and workflows

### Core entities

- Lead (ProspectID): dynamic schema; fields discovered via Get Metadata
- Activity: typed by ActivityEvent codes
- Opportunity
- Task
- Company/Account
- PortalUser (Lead registered into a portal)
- Widget
- Webhook

### Mermaid ER diagram

```mermaid
erDiagram
  LEAD {
    string ProspectID PK
    string EmailAddress
    string Phone
    string FirstName
    string LastName
    string LeadType
    string OwnerId
    datetime CreatedOn
  }

  PORTAL_USER {
    string LeadId FK
    string PortalId
    string AuthKey
    datetime AuthKeyExpiresAt
  }

  ACTIVITY {
    string ActivityId PK
    string ProspectID FK
    string ActivityEvent
    datetime CreatedOn
  }

  OPPORTUNITY {
    string OpportunityId PK
    string ProspectID FK
    string OpportunityType
    datetime CreatedOn
  }

  TASK {
    string TaskId PK
    string ProspectID FK
    string OpportunityId FK
    datetime DueOn
    string Status
  }

  COMPANY {
    string CompanyId PK
    string CompanyName
    string CompanyTypeName
  }

  WEBHOOK {
    string WebhookId PK
    string WebhookEvent
    string Url
    string ContentType
    int StatusCode
  }

  WIDGET {
    string WidgetId PK
    string Name
    string Description
    int StatusCode
  }

  LEAD ||--o{ ACTIVITY : "has"
  LEAD ||--o{ OPPORTUNITY : "has"
  LEAD ||--o{ TASK : "has"
  LEAD }o--o{ COMPANY : "related via RelatedCompanyId"
  LEAD ||--o{ PORTAL_USER : "registers as"
```

### Common workflows

#### Inbound portal registration and login

1) Backend gets PublicAuthKey + RegisterToken (non-expiring).
2) Portal registers lead via Register API (creates or updates lead as portal user).
3) Portal signs in via password or OTP.
4) Sign-in returns AuthKey (private; ~4 hour validity).
5) Use AuthKey for Change Password and Sign Out.

#### Lead ingestion from external forms (server-side)

- Use Lead.Capture, passing attribute/value pairs.
- Use LeadUpdateBehavior to control update behavior.
- Use Async capture endpoints when you cannot retry reliably.

#### Webhook-driven sync

- Create a webhook for the event types you need.
- Implement a receiving endpoint that supports HEAD and always returns 200 OK with JSON status.
- Log deliveries and correlate to LeadSquared webhook history.

## Endpoint reference

### Global request/response conventions

- Content-Type for JSON bodies: `application/json`
- Auth: typically accessKey/secretKey query params OR x-LSQ-* headers (Sales CRM v2)
- Portal endpoints: require portal headers (Authorization, x-lsq-registertoken, x-lsq-portalid)

---

## Portal API

Note: `{host}` here refers to the Portal API host (portalapi-<region>.leadsquared.com).

### Get Public Auth Key

- Method: GET
- Path: `/api/Access/PublicToken`
- Auth: `accessKey` + `secretKey` (query)
- Request headers: none required
- Response: `{ "PublicAuthKey": "<base64-like-string>" }`
- Status codes: 200, 400, 401, 404 (and possibly 500)
- Sample curl:
  ```bash
  curl -sS -X GET \
    "https://portalapi-in21.leadsquared.com/api/Access/PublicToken?accessKey=ACCESS&secretKey=SECRET"
  ```

### Get Portal Registration Token

- Method: GET
- Path: `/api/Access/GetRegisterToken`
- Auth: `accessKey` + `secretKey` (query)
- Response: `"registration-token-string"`
- Status codes: 200, 400, 401, 404
- Sample curl:
  ```bash
  curl -sS -X GET \
    "https://portalapi-in21.leadsquared.com/api/Access/GetRegisterToken?accessKey=ACCESS&secretKey=SECRET"
  ```

### Register

- Method: POST
- Path: `/api/Authentication/v2/Register`
- Auth headers (mandatory):
  - `Authorization: <PublicAuthKey>`
  - `x-lsq-registertoken: <RegisterToken>`
  - `x-lsq-portalid: <PortalId>`
- Body schema:
  - `RegisterOnlyNewLead` (bool, optional; default false)
  - `LeadFields` (array of `{Attribute, Value}`)
- Example request body:
  ```json
  {
    "RegisterOnlyNewLead": true,
    "LeadFields": [
      { "Attribute": "mx_Portal_Confirm_Password", "Value": "Samplepassword@123" },
      { "Attribute": "mx_Portal_Password", "Value": "Samplepassword@123" },
      { "Attribute": "EmailAddress", "Value": "johnwick@example.com" }
    ]
  }
  ```
- Response schema:
  ```json
  {
    "LeadId": "e3e1f3d5-17c7-422e-b2ff-752069e5a010",
    "Message": "Registration Successful"
  }
  ```
- Status codes: 200, 400, 401, 404
- Sample curl:
  ```bash
  curl -sS -X POST "https://portalapi-in21.leadsquared.com/api/Authentication/v2/Register" \
    -H "Content-Type: application/json" \
    -H "Authorization: PUBLIC_AUTH_KEY" \
    -H "x-lsq-registertoken: REGISTER_TOKEN" \
    -H "x-lsq-portalid: PORTAL_ID" \
    -d '{"RegisterOnlyNewLead":true,"LeadFields":[{"Attribute":"mx_Portal_Confirm_Password","Value":"Samplepassword@123"},{"Attribute":"mx_Portal_Password","Value":"Samplepassword@123"},{"Attribute":"EmailAddress","Value":"johnwick@example.com"}]}'
  ```

### Sign In with Password

- Method: POST
- Path: `/api/Authentication/v2/Signin`
- Auth headers (mandatory):
  - `Authorization: <PublicAuthKey>`
  - `x-lsq-registertoken: <RegisterToken>`
  - `x-lsq-portalid: <PortalId>`
- Body example:
  ```json
  { "EmailAddress": "johnwick@example.com", "Password": "Samplepassword@123" }
  ```
- Alternate body (search key):
  ```json
  {
    "Password": "examplepassword",
    "SearchKeyData": { "SchemaName": "mx_PAN_Number", "Value": "SSKKPPYY222" }
  }
  ```
- Response:
  ```json
  { "AuthKey": "<private-auth-key>", "LeadId": "<lead-guid>" }
  ```
- Notes:
  - AuthKey is valid ~4 hours and is required for Change Password / Sign Out.

### Get Sign In OTP

- Method: POST
- Path: `/api/Authentication/v2/SigninOTP/Get`
- Headers: same as Sign In with Password
- Request:
  ```json
  { "FieldSchemaName": "Phone", "FieldContent": "+14-157415569" }
  ```
- Response:
  ```json
  {
    "Code": "<opaque-code>",
    "FieldContent": "+14-157415569",
    "Message": null,
    "Status": "Success"
  }
  ```

### Sign In with OTP

- Method: POST
- Path: `/api/Authentication/v2/Signin`
- Headers: same as Sign In with Password
- Required inputs (flow):
  - `Code` and `FieldContent` from Get Sign In OTP response
  - OTP received by the user (sent to the phone specified)
- Body example (validate in Postman docs for exact schema):
  ```json
  {
    "Code": "<opaque-code>",
    "FieldContent": "+14-157415569",
    "OTP": "123456"
  }
  ```
- Response (expected): same shape as password sign-in:
  ```json
  { "AuthKey": "<private-auth-key>", "LeadId": "<lead-guid>" }
  ```

### Forgot Password

- Method: POST
- Path: `/api/Authentication/v2/SecureForgotPassword`
- Headers: same as Sign In with Password
- Body example:
  ```json
  { "EmailAddress": "johnwick@example.com" }
  ```
- Response example:
  ```json
  { "Status": "Success", "Message": "Reset link sent successfully" }
  ```

### Reset Password

- Method: POST
- Path: `/api/Authentication/v2/ResetPassword`
- Headers: same as Sign In with Password
- Body example:
  ```json
  {
    "Password": "Samplepassword@123",
    "LeadId": "a822e018-80a4-4a86-bd9d-9855710109ff",
    "TemporaryPassword": "12078b6f730c675484812414f8cd806a154b87735472460e1ff46126eed3f14c"
  }
  ```
- Response example:
  ```json
  { "IsSuccessful": true, "ResponseText": "Password changed successfully" }
  ```

### Change Password

- Method: POST
- Path: `/api/Settings/v2/ChangePassword`
- Headers (mandatory):
  - `Authorization: <AuthKey>` (private auth key from sign-in)
  - `x-lsq-registertoken: <RegisterToken>`
  - `x-lsq-portalid: <PortalId>`
- Body:
  ```json
  { "CurrentPassword": "OldSamplepassword@123", "NewPassword": "NewSamplepassword@123" }
  ```
- Response:
  ```json
  { "IsSuccessful": true, "ResponseText": "Password changed successfully" }
  ```

### Sign Out

- Method: POST
- Path: `/api/Settings/V2/SignOut`
- Headers:
  - `Authorization: <AuthKey>`
  - `x-lsq-registertoken: <RegisterToken>`
  - `x-lsq-portalid: <PortalId>`
- Response:
  ```json
  { "IsSuccessful": true, "ResponseText": "Lead signed out successfully" }
  ```

### Portal Auto Login – Generate Tenant Auth Key

- Method: GET
- Path: `/api/Access/GetAutoLoginAuthkey`
- Auth: `accessKey` + `secretKey` in query string
- Response: `"tenant-auth-key-string"` (non-expiring)

### Portal Auto Login – Generate Lead-Level Auth Key

- Method: POST
- Path: `/api/AutoLogin/Generate?authkey=<tenant-auth-key>`
- Body:
  ```json
  { "LeadId": "<lead-guid>", "PortalId": "<portal-guid>" }
  ```
- Response:
  - Returns a lead-level auth key intended to be appended to portal URLs as query params (e.g., `...?leadId=&portalId=&authKey=`).
  - Token validity: ~4 hours.

---

## Widgets

### Retrieve Widgets

- Method: POST
- Path: `/api/Widget/Retrieve`
- Auth: `accessKey` + `secretKey` (query)
- Request example:
  ```json
  {
    "Parameter": { "SearchText": "University Widget", "StatusCode": 0 },
    "Paging": { "PageIndex": 1, "PageSize": 25 }
  }
  ```

### Retrieve Widget Snippet

- Method: GET
- Path: `/api/Widget/RetrieveSnippet?widgetId=<WidgetId>`
- Auth: `accessKey` + `secretKey` (query)
- Response: JavaScript snippet string that can be embedded in a website.

---

## Webhooks

### Best practices

- Support HTTP HEAD (handshake)
- Always respond; recommended JSON response with Status/StatusReason
- Always return 200 OK (even on your internal errors); signal error in JSON body to avoid disabling in LeadSquared
- Keep detailed logs

### Create a Webhook

- Method: POST
- Path: `/v2/Webhook.svc/Create`
- Auth: `accessKey` + `secretKey` (query)
- Content-Type: `application/json`
- Body example:
  ```json
  {
    "Description": "Description of webhook",
    "URL": "https://example.com/webhooks/lsq",
    "Method": "POST",
    "ContentType": "application/json",
    "WebhookEvent": "1",
    "IsSpecificLandingPage": false,
    "NotifyOnFailure": true,
    "WebhookProperties": null,
    "CustomHeaders": [
      { "Key": "x-api-key", "Value": "example" }
    ]
  }
  ```

### Retrieve a Webhook

- Method: POST
- Path: `/v2/Webhook.svc/Retrieve`
- Auth: `accessKey` + `secretKey` (query)
- Request example:
  ```json
  {
    "Parameter": {
      "Type": "Webhook",
      "WebhookEvent": "Lead_Post_Create",
      "StatusCode": 0,
      "WebhookId": "",
      "SearchText": ""
    },
    "Sorting": { "ColumnName": "ModifiedOn", "Direction": "1" },
    "Paging": { "PageIndex": 1, "PageSize": 25 }
  }
  ```
- Note: docs recommend passing WebhookEvent to minimize errors.
- WebhookEvent includes many events (Lead create/update, Landing page submission, Task events, User events, Opportunity events, etc.).

### Update a Webhook

- Method: POST
- Path: `/v2/Webhook.svc/Update`
- Auth: `accessKey` + `secretKey` (query)
- Note: WebhookId is mandatory.

### Delete a Webhook

- Method: GET
- Path: `/v2/Webhook.svc/Delete?webhookId=<WebhookId>`
- Auth: `accessKey` + `secretKey` (query)

---

## Core Sales CRM v2 APIs (portal-relevant)

### Authenticate a User

- Method: GET
- Path: `/v2/Authentication.svc/UserByAccessKey.Get`
- Auth: `accessKey` + `secretKey` (query)
- Response includes user details and `LSQCommonServiceURLs` (api/app/tracking/etc.).

### Get Lead Metadata

- Method: GET
- Path: `/v2/LeadManagement.svc/LeadsMetaData.Get`
- Auth: accessKey/secretKey
- Optional query: `excludeOptionSets=1` to omit dropdown options and improve performance.
- Response: array of field metadata including SchemaName, DataType, IsMandatory, etc.

### Capture Leads

- Method: POST
- Path: `/v2/LeadManagement.svc/Lead.Capture`
- Auth: accessKey/secretKey
- Optional query param: `LeadUpdateBehavior`:
  - `DoNotUpdate`
  - `UpdateOnlyEmptyFields`
  - `DoNotUpdateUniqueFields`
- Request: array of `{Attribute, Value}`
- Response:
  ```json
  {
    "Status": "Success",
    "Message": { "Id": "<lead-id>", "RelatedId": "<activity-id?>", "IsCreated": true }
  }
  ```

### Search Leads by Criteria

- Method: POST
- Path: `/v2/LeadManagement.svc/Leads.Get`
- Auth: accessKey/secretKey
- Request example:
  ```json
  {
    "Parameter": { "LookupName": "CreatedOn", "LookupValue": "2025-01-01 14:36:59", "SqlOperator": ">" },
    "Columns": { "Include_CSV": "ProspectID, FirstName, LastName, EmailAddress" },
    "Sorting": { "ColumnName": "FirstName", "Direction": "1" },
    "Paging": { "PageIndex": 1, "PageSize": 100 },
    "Attribute": "LeadType",
    "Value": "OT_0"
  }
  ```
- Notes:
  - PageSize max: 1000
  - LeadType rules apply when Object Types are enabled

---

## Change log and breaking-change detection

- LeadSquared versioning: breaking changes get new version; current is v2.
- Postman strategy:
  - Fork collection with “watch original collection”
  - Use “Pull Changes” to sync updates
- Historical: v2 introduced accessKey/secretKey and removed Auth-Token.

---

## Testing and tooling

### Postman setup

- Define variables: AccessKey, SecretKey, Host
- Mark AccessKey/SecretKey as secret in Postman environment

### Mock servers

- Use Postman Mock Servers or a local mock (e.g., WireMock) to test contract and failure cases:
  - 401 wrong host
  - 429 throttling
  - 500 error schema
  - webhook HEAD handshake and 200-OK-with-error-body rule

### Contract tests

- Validate:
  - JSON schema of responses for portal auth endpoints
  - Pagination max page size behaviors
  - Rate-limit backoff and retry

### Webhook test harness

- Implement:
  - HEAD -> 200
  - POST -> always 200; body includes {Status, StatusReason}
  - request logging + signature verification if you add shared secret in CustomHeaders

---

## Sources (URLs)

Primary:
- https://apidocs.leadsquared.com/overview/
- https://apidocs.leadsquared.com/api-host/
- https://apidocs.leadsquared.com/authentication/
- https://apidocs.leadsquared.com/error-handling/
- https://apidocs.leadsquared.com/rate-limits/
- https://apidocs.leadsquared.com/portal-api/
- https://apidocs.leadsquared.com/webhooks/
- https://www.postman.com/leadsquaredapi/

Selected endpoints (examples):
- https://apidocs.leadsquared.com/capture-lead/
- https://apidocs.leadsquared.com/meta-data/
- https://apidocs.leadsquared.com/search-by-lead-criteria/
- https://apidocs.leadsquared.com/get-public-auth-key/
- https://apidocs.leadsquared.com/get-portal-registration-token/
- https://apidocs.leadsquared.com/register/
- https://apidocs.leadsquared.com/sign-in/
- https://apidocs.leadsquared.com/get-sign-in-otp/
- https://apidocs.leadsquared.com/forgot-password/
- https://apidocs.leadsquared.com/reset-password/
- https://apidocs.leadsquared.com/change-password/
- https://apidocs.leadsquared.com/portals-sign-out/
- https://apidocs.leadsquared.com/create-a-webhook/
- https://apidocs.leadsquared.com/retrieve-a-webhook/
- https://apidocs.leadsquared.com/delete-a-webhook/
- https://apidocs.leadsquared.com/async-api/
- https://apidocs.leadsquared.com/user-authentication/

Reference note:
- Historical v2 auth change: https://help.leadsquared.com/news/leadsquared-update-28-september-2013/
```

Key claims in the assembled Markdown file are grounded in LeadSquared’s docs: API fundamentals (REST/JSON/v2/UTC datetime) citeturn37view0, region hosts citeturn20view0turn27view0, key auth patterns and security guidance citeturn41search9turn15view0turn17view0, rate limits citeturn42view0turn41search13, error schema and logging guidance citeturn42view1, pagination max page size citeturn30view0, portal endpoint signatures and responses citeturn15view0turn15view1turn45view3turn17view0turn45view5turn44view6turn45view7turn44view8turn44view9turn44view10, webhooks endpoints and best practices citeturn12view2turn12view0turn12view1turn13search0, and lead capture + metadata/search behaviors citeturn39view1turn32view0turn30view0turn43view0.

## Change detection, testing strategy, and maintenance model

LeadSquared’s own recommended maintenance loop for keeping collections current—forking collections with update notifications and using “Pull Changes”—is well-suited to keeping a single-file Markdown “portal spec” in sync. citeturn35view2turn35view0

For integration quality, the docs highlight three operational patterns you should encode in tests:
- **Host correctness**: region mismatch yields 401; automate discovery via `UserByAccessKey.Get` and/or parse the “invalid host” 401 message. citeturn20view0turn43view0
- **Error body parsing**: expect `ExceptionType` and `ExceptionMessage` on 500-class failures. citeturn42view1
- **Rate-limit tolerance**: implement bulk endpoints and throttling; recognize 429. citeturn42view0turn17view0

Finally, consider using LeadSquared Async APIs for “near-zero leakage” ingestion where your portal cannot safely retry, noting that Async retries up to 10 times on non-application errors with defined intervals and returns a `RequestId` rather than the final object payload. citeturn42view2turn41search18