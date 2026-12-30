# REST API Testing – Bug Reports

**Project:** REST API Testing & Automation Framework  
**Application Under Test:** Restful Booker API  
**Base URL:** https://restful-booker.herokuapp.com  
**Testing Tool:** Python, Pytest, Requests  
**Testing Type:** Negative API Testing

---

## API-BUG-001: Server returns 500 when firstname is missing

| Field | Details |
|---|---|
| Bug ID | API-BUG-001 |
| Module | Booking – Create Booking |
| Severity | High (proposed) |
| Priority | High (proposed) |
| Status | Observed – Needs investigation |

**Description:**  
The API returns an Internal Server Error when a booking is created without the required `firstname` field.

**Steps to Reproduce:**
1. Send a POST request to `/booking`.
2. Remove the `firstname` field from the request body.
3. Submit the request.
4. Observe the response.

**Test Data:**
```json
{
  "lastname": "Jaiswal",
  "totalprice": 150,
  "depositpaid": true,
  "bookingdates": {
    "checkin": "2026-12-30",
    "checkout": "2027-01-02"
  },
  "additionalneeds": "Breakfast"
}
```

**Expected Result:**  
The API should return a controlled client validation error, such as HTTP 400 or 422.

**Actual Result:**
- HTTP Status: 500
- Response: `Internal Server Error`

---

## API-BUG-002: Invalid totalprice is accepted and converted to null

| Field | Details |
|---|---|
| Bug ID | API-BUG-002 |
| Module | Booking – Create Booking |
| Severity | Medium (proposed) |
| Priority | Medium (proposed) |
| Status | Observed – Needs investigation |

**Description:**  
The API accepts a string value for `totalprice`, although the field is expected to contain an integer.

**Steps to Reproduce:**
1. Send a POST request to `/booking`.
2. Set `totalprice` to `"invalid"`.
3. Submit the request.
4. Inspect the response body.

**Test Data:**
```json
{
  "firstname": "Divya",
  "lastname": "Jaiswal",
  "totalprice": "invalid",
  "depositpaid": true,
  "bookingdates": {
    "checkin": "2026-12-30",
    "checkout": "2027-01-02"
  },
  "additionalneeds": "Breakfast"
}
```

**Expected Result:**  
The API should reject the invalid data type with an appropriate validation error.

**Actual Result:**
- HTTP Status: 200
- Returned `totalprice`: `null`
- Booking was created.

---

## API-BUG-003: Invalid depositpaid value is converted to true

| Field | Details |
|---|---|
| Bug ID | API-BUG-003 |
| Module | Booking – Create Booking |
| Severity | Medium (proposed) |
| Priority | Medium (proposed) |
| Status | Observed – Needs investigation |

**Description:**  
The API accepts the string `"yes"` for `depositpaid`, which is expected to be a Boolean field.

**Steps to Reproduce:**
1. Send a POST request to `/booking`.
2. Set `depositpaid` to `"yes"`.
3. Submit the request.
4. Inspect the response body.

**Test Data:**
```json
{
  "firstname": "Divya",
  "lastname": "Jaiswal",
  "totalprice": 150,
  "depositpaid": "yes",
  "bookingdates": {
    "checkin": "2026-12-30",
    "checkout": "2027-01-02"
  },
  "additionalneeds": "Breakfast"
}
```

**Expected Result:**  
The API should reject the string value and require a Boolean (`true` or `false`).

**Actual Result:**
- HTTP Status: 200
- Returned `depositpaid`: `true`
- Booking was created.

---

## API-BUG-004: Invalid check-in date is accepted

| Field | Details |
|---|---|
| Bug ID | API-BUG-004 |
| Module | Booking – Create Booking |
| Severity | High (proposed) |
| Priority | High (proposed) |
| Status | Observed – Needs investigation |

**Description:**  
The API accepts an invalid date string for `bookingdates.checkin` and transforms it into a malformed date value.

**Steps to Reproduce:**
1. Send a POST request to `/booking`.
2. Set `bookingdates.checkin` to `"not-a-date"`.
3. Submit the request.
4. Inspect the response body.

**Test Data:**
```json
{
  "firstname": "Divya",
  "lastname": "Jaiswal",
  "totalprice": 150,
  "depositpaid": true,
  "bookingdates": {
    "checkin": "not-a-date",
    "checkout": "2027-01-02"
  },
  "additionalneeds": "Breakfast"
}
```

**Expected Result:**  
The API should reject the invalid date format with a controlled validation error.

**Actual Result:**
- HTTP Status: 200
- Returned check-in date: `0NaN-aN-aN`
- Booking was created.

---

## Summary

| Bug ID | Issue | Severity | Status |
|---|---|---|---|
| API-BUG-001 | Missing firstname returns 500 | High | Observed |
| API-BUG-002 | Invalid totalprice becomes null | Medium | Observed |
| API-BUG-003 | Invalid depositpaid becomes true | Medium | Observed |
| API-BUG-004 | Invalid date becomes malformed value | High | Observed |

**Total findings documented: 4**

**Note:** Severity and priority are proposed QA assessments, not confirmed defects. Validate each finding against the API's documented contract before formally reporting it to the API owner.