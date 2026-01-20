# Authentication Flow – Employee Management API

Base URL:
http://127.0.0.1:5000

This application uses **JWT (JSON Web Token)** authentication implemented using the **PyJWT** library.

All employee-related endpoints are protected and require a valid JWT token.

---

## 🔐 Authentication Overview

Authentication is token-based and stateless.
Once a token is generated, it must be sent with every protected request.

No session data is stored on the server.

---

## Step 1: Client Sends Login Request

The client initiates authentication by sending a login request.

### Endpoint


POST /api/auth/login


### Request Body (JSON)
```json
{
  "username": "tester"
}

```
### Step 2: Server Validates Login Request

When the server receives the login request, it performs the following checks:

Validates the request payload

Confirms the username is provided

(For this project) skips database validation and assumes a valid user

If the request is invalid, the server responds with:

401 Unauthorized
---



``
###  Step 3: JWT Token Generation

If validation is successful, the server:

Creates a JWT payload

Signs the token using a secret key

Sets an expiration time

Encodes the token using the HS256 algorithm

---

``

### Step 4: Token Sent to Client

The generated token is returned to the client.

Response Body
{
  "token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9..."
}


The client must store this token securely.

---

``

### Step 5: Client Sends Token with Requests

For every protected API request, the client includes the token in the request header.

Authorization Header Format
Authorization: Bearer <JWT_TOKEN>



### Step 6: Token Verification on Each Request

For every incoming protected request, the server performs the following steps:

Extracts the token from the Authorization header

Verifies the token signature

Checks token expiration

Decodes token payload

Grants access only if the token is valid

If any step fails, the server responds with:

401 Unauthorized

-----


### Authentication Summary

The authentication process ensures:

Stateless security

No server-side sessions

Token-based access control

Secure access to all employee endpoints

This approach improves scalability and simplifies request validation.