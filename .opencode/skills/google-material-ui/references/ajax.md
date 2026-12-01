# Safe AJAX and progressive enhancement

Start with semantic links and forms, then add asynchronous requests when they improve the workflow. Do not make basic content depend on a successful script or network request.

## Request contract

- Use GET for safe reads and the appropriate non-GET method for mutations.
- Validate and authorize on the server. Client-side visibility is not access control.
- Protect cookie-authenticated mutations with CSRF tokens or an explicit same-site policy.
- Send only required fields. Keep credentials and secrets out of URLs and client-readable stores.
- Parse the response content type and status. A 200 response with an error payload is not automatically success.
- Show loading, empty, error, and success states without losing existing input or focus.

## Race and lifecycle handling

- Disable only the controls that need protection from duplicate submission.
- Cancel stale requests with `AbortController` when new input supersedes them or the component unmounts.
- Use a timeout and handle abort, network error, HTTP error, invalid JSON, and partial updates separately.
- Do not insert untrusted HTML with `innerHTML`. Use text APIs or sanitized, application-owned rendering.
- Preserve focus and scroll position unless the user's action clearly requires a change.

`assets/ajax.js` demonstrates timeout, cancellation, status handling, JSON parsing, and CSRF-header support. It is a starting point, not a complete accessibility or security implementation.

## htmx alternative

When htmx is already present, use its request indicators, `hx-sync`/abort support, response error events, and normal HTML form fallback instead of building a separate request framework. The same validation, CSRF, focus, and error-state requirements apply.
