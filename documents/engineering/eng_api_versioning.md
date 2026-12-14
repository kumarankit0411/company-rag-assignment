# API Versioning Standard

Public REST APIs must version in the URL path. Breaking changes never ship in-place on a stable major version.

## Policy

Breaking changes require a **new major version** `/v2`. Breaking changes include removed fields, semantic changes to enums, auth scope changes, and error code remapping. Additive optional fields are allowed in minor releases with changelog notice.

Publish OpenAPI specs in the developer portal for each major version. SDKs release within **30 days** of API GA for a major version.

## Sunset

Deprecated versions receive **12 months** of support from deprecation announcement. Headers `Sunset` and `Deprecation` follow RFC 8594. Traffic dashboards alert when deprecated version exceeds **5%** share late in sunset window.
