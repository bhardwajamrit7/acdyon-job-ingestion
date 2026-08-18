# Track 1 — Ingestion Design

## 1. Detection Surface

Automated job ingestion can be detected through signals such as request frequency, repeated request patterns, unusual traffic volume, missing normal browser behavior, and server-side rate limiting or bot-detection mechanisms.

This project does not attempt to bypass these protections. The live implementation uses Remote OK's permitted public JSON API rather than scraping a protected platform.

## 2. Ingestion Strategy + Fallback

The primary ingestion source is Remote OK's public JSON API. The ingestion client is isolated in `RemoteOKClient`, keeping source-specific logic separate from processing, storage, API, and frontend layers.

If the source becomes unavailable or access is no longer permitted, the system should stop safely rather than attempt to bypass the restriction. A permitted public RSS/API source or a controlled sandbox could be used as a fallback without changing the rest of the application architecture.

## 3. Resilience

The ingestion layer uses an HTTP timeout and the API exposes an explicit failure response when ingestion fails.

The system should also account for HTTP failures, rate limits, empty responses, malformed records, and changes to the source response structure. Invalid or unexpected source data should be rejected or handled explicitly rather than silently stored.

With more time, I would add structured logging, retry/backoff for appropriate transient failures, stronger validation tests, and monitoring around ingestion failures and source changes.

## 4. Where We Stop

The system stops at the boundary of permitted public access.

We do not bypass CAPTCHA, authentication, anti-bot protections, rate limits, or other access controls. If the source blocks automated access or changes its access requirements, the correct response is to stop ingestion and use a permitted fallback source or controlled sandbox.

This keeps the implementation focused on demonstrating reliable ingestion engineering without attempting to defeat platform security controls.