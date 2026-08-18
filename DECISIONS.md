# Engineering Decisions

## 1. Why this ingestion strategy?

I chose Remote OK's public JSON API instead of directly scraping a protected job platform such as LinkedIn or Indeed. The protected-platform approach would add CAPTCHA, bot-detection, rate-limiting, and account/IP blocking risks that are unnecessary for demonstrating the ingestion pipeline. Remote OK provides real job data through a public endpoint without authentication or CAPTCHA bypass, while still demonstrating the core ingestion flow.

Source-specific logic is isolated in `RemoteOKClient`, so another permitted source can be added later without rewriting the database or API layers.

## 2. Trade-off under the time limit

I chose SQLite instead of introducing a production database such as PostgreSQL. SQLite keeps the deployment simple and is sufficient for this assessment. With a full week, I would improve the ingestion scheduler, add stronger observability and automated tests, and evaluate PostgreSQL based on deployment and scale requirements.

## 3. AI usage

AI tools were used as an implementation and review assistant during development. I personally ran the application, inspected the live source response, verified the ingestion and API behavior, tested the frontend, and reviewed the generated implementation before using it.