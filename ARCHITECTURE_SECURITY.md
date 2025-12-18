# RCN Secure Messaging System - Security-Focused Architecture

## System Architecture Diagram Description

### Overview
The RCN Secure Message Exchange System implements a **zero-knowledge, end-to-end encrypted architecture** where the server acts purely as a relay without access to encryption keys or plaintext messages. This design ensures that even if the server is compromised, no sensitive information is exposed.

---

## Architecture Components & Security Layers

```
┌─────────────────────────────────────────────────────────────────────┐
│                         CLIENT DEVICE A                              │
│  ┌───────────────────────────────────────────────────────────────┐  │
│  │              TRUSTED SECURITY ZONE                             │  │
│  │  ┌────────────────────────────────────────────────────────┐   │  │
│  │  │  USER INPUT: "Secret Message"                          │   │  │
│  │  └────────────────────────────────────────────────────────┘   │  │
│  │                          ▼                                     │  │
│  │  ┌────────────────────────────────────────────────────────┐   │  │
│  │  │  ENCRYPTION KEY (User-Controlled)                      │   │  │
│  │  │  Key: "mysecretkey123"                                 │   │  │
│  │  │  ⚠ NEVER leaves this device                            │   │  │
│  │  └────────────────────────────────────────────────────────┘   │  │
│  │                          ▼                                     │  │
│  │  ┌────────────────────────────────────────────────────────┐   │  │
│  │  │  RCN ENCRYPTION (Client-Side)                          │   │  │
│  │  │  • 128-bit block cipher                                │   │  │
│  │  │  • 16 Feistel rounds                                   │   │  │
│  │  │  • Zigzag transposition                                │   │  │
│  │  │  • Matrix LU substitution                              │   │  │
│  │  │  Output: "a3f7e9b2c4d8f1a5c6b9..."                     │   │  │
│  │  └────────────────────────────────────────────────────────┘   │  │
│  └───────────────────────────────────────────────────────────────┘  │
└──────────────────────────────┬──────────────────────────────────────┘
                               │ ONLY ENCRYPTED DATA
                               │ transmitted over network
                               ▼
┌─────────────────────────────────────────────────────────────────────┐
│                    UNTRUSTED NETWORK ZONE                            │
│  ┌───────────────────────────────────────────────────────────────┐  │
│  │         WebSocket Connection (Can be intercepted)             │  │
│  │                                                                │  │
│  │  Transmitted: {                                               │  │
│  │    "username": "umer.khan",                                   │  │
│  │    "encrypted": "a3f7e9b2c4d8f1a5c6b9...",                    │  │
│  │    "timestamp": "19:43"                                       │  │
│  │  }                                                             │  │
│  │                                                                │  │
│  │  ✓ Eavesdropper sees only ciphertext                          │  │
│  │  ✓ Cannot decrypt without key                                 │  │
│  │  ✓ MITM attack yields no plaintext                            │  │
│  └───────────────────────────────────────────────────────────────┘  │
└──────────────────────────────┬──────────────────────────────────────┘
                               ▼
┌─────────────────────────────────────────────────────────────────────┐
│                      SERVER (ZERO-KNOWLEDGE)                         │
│  ┌───────────────────────────────────────────────────────────────┐  │
│  │              UNTRUSTED / COMPROMISED ZONE                      │  │
│  │                                                                │  │
│  │  ┌──────────────────────────────────────────────────────────┐ │  │
│  │  │  Flask + SocketIO Server                                 │ │  │
│  │  │  • Receives: ENCRYPTED messages only                     │ │  │
│  │  │  • Stores: ENCRYPTED messages only                       │ │  │
│  │  │  • Relays: ENCRYPTED messages only                       │ │  │
│  │  │                                                           │ │  │
│  │  │  ⚠ NO ACCESS TO:                                         │ │  │
│  │  │    ✗ Encryption keys                                     │ │  │
│  │  │    ✗ Plaintext messages                                  │ │  │
│  │  │    ✗ User passwords (hashed only)                        │ │  │
│  │  └──────────────────────────────────────────────────────────┘ │  │
│  │                                                                │  │
│  │  Security Functions:                                           │  │
│  │  • User authentication (session management)                   │  │
│  │  • Message routing and broadcasting                           │  │
│  │  • Active user tracking                                       │  │
│  │  • Timestamp generation                                       │  │
│  │                                                                │  │
│  │  Even if server is hacked:                                     │  │
│  │  ✓ Attacker gets only encrypted messages                      │  │
│  │  ✓ Cannot read past or future communications                  │  │
│  │  ✓ User keys remain secure on client devices                  │  │
│  └───────────────────────────────────────────────────────────────┘  │
└──────────────────────────────┬──────────────────────────────────────┘
                               │ Broadcast encrypted to all users
                               ▼
┌─────────────────────────────────────────────────────────────────────┐
│                         CLIENT DEVICE B                              │
│  ┌───────────────────────────────────────────────────────────────┐  │
│  │              TRUSTED SECURITY ZONE                             │  │
│  │  ┌────────────────────────────────────────────────────────┐   │  │
│  │  │  RECEIVES: "a3f7e9b2c4d8f1a5c6b9..."                    │   │  │
│  │  └────────────────────────────────────────────────────────┘   │  │
│  │                          ▼                                     │  │
│  │  ┌────────────────────────────────────────────────────────┐   │  │
│  │  │  ENCRYPTION KEY (User Must Know)                        │   │  │
│  │  │  Correct Key: "mysecretkey123" ✓                        │   │  │
│  │  │  Wrong Key:   "wrongkey" ✗                              │   │  │
│  │  └────────────────────────────────────────────────────────┘   │  │
│  │                          ▼                                     │  │
│  │  ┌────────────────────────────────────────────────────────┐   │  │
│  │  │  RCN DECRYPTION (Client-Side)                          │   │  │
│  │  │                                                         │   │  │
│  │  │  If CORRECT key:                                       │   │  │
│  │  │    → "Secret Message" ✓ READABLE                       │   │  │
│  │  │                                                         │   │  │
│  │  │  If WRONG/NO key:                                      │   │  │
│  │  │    → "🔒 Encrypted (wrong key)" ✗                      │   │  │
│  │  └────────────────────────────────────────────────────────┘   │  │
│  │                          ▼                                     │  │
│  │  ┌────────────────────────────────────────────────────────┐   │  │
│  │  │  DISPLAY TO USER                                        │   │  │
│  │  │  Shows plaintext only if key is correct                 │   │  │
│  │  └────────────────────────────────────────────────────────┘   │  │
│  └───────────────────────────────────────────────────────────────┘  │
└─────────────────────────────────────────────────────────────────────┘
```

---

## Security Guarantees by Layer

### 1. **Client Security Zone (Trusted)**

**Components:**
- User input interface
- Encryption key storage (in-memory only)
- RCN cipher implementation
- Decryption engine

**Security Properties:**
- ✅ **Key Isolation:** Encryption keys never leave the device
- ✅ **Client-Side Encryption:** All encryption occurs before network transmission
- ✅ **Memory-Only Keys:** No persistent storage of keys or plaintext
- ✅ **User Control:** Users have complete control over their encryption keys

**Threat Model Protection:**
- Protected against: Network eavesdropping, server compromise
- Vulnerable to: Local device compromise (keylogger, malware)

### 2. **Network Layer (Untrusted)**

**Data in Transit:**
```json
{
  "username": "umer.khan",          // Public metadata
  "encrypted": "a3f7e9b2...",       // Encrypted payload (safe)
  "timestamp": "19:43"               // Public metadata
}
```

**Security Properties:**
- ✅ **Confidentiality:** Only ciphertext transmitted
- ✅ **No Plaintext Leakage:** Impossible to recover message without key
- ✅ **Eavesdropper Protection:** Passive interception yields no information

**Current Limitations:**
- ⚠️ Uses WebSocket (WS) - can be upgraded to WSS for transport encryption
- ⚠️ Metadata exposed (usernames, timestamps) - protected by E2E encryption of content

**Recommendations:**
- Deploy with HTTPS/WSS in production
- Consider VPN for additional transport security

### 3. **Server Layer (Zero-Knowledge / Untrusted)**

**Server Knowledge:**
```
✓ CAN ACCESS:
  - Usernames (for routing)
  - Encrypted messages (ciphertext only)
  - Timestamps
  - Connection metadata (IP addresses, session IDs)

✗ CANNOT ACCESS:
  - Encryption keys
  - Plaintext messages
  - User passwords (stored hashed)
  - Message content
```

**Security Properties:**
- ✅ **Zero-Knowledge Architecture:** Server has no way to decrypt messages
- ✅ **Encrypted Storage:** Message history stored in encrypted form only
- ✅ **Honest-but-Curious Model:** Even curious admin cannot read messages
- ✅ **Breach Resilience:** Server compromise doesn't expose communications

**Attack Scenarios & Protection:**

| Attack | Impact | Mitigation |
|--------|--------|-----------|
| Server Hacked | ⚠️ Encrypted messages stolen | ✓ No plaintext exposed, keys safe on clients |
| Database Breach | ⚠️ History compromised | ✓ All data encrypted, useless without keys |
| Malicious Admin | ⚠️ Logs/monitors traffic | ✓ Only sees ciphertext, cannot decrypt |
| Server Code Injection | ⚠️ Modified relay logic | ✓ Client-side encryption prevents tampering |

---

## Security Flow Diagrams

### Message Sending Flow (Security Perspective)

```
[USER A DEVICE - TRUSTED]
        │
        │ 1. User types: "Attack at dawn"
        │
        ▼
    ┌─────────────────────┐
    │ Encryption Key      │
    │ "operation2024"     │
    │ (User's Secret)     │
    └─────────────────────┘
        │
        │ 2. Encrypt with RCN Cipher
        │    (128-bit, 16 rounds)
        ▼
    "9f3a2e1b8c7d..."
    (Ciphertext)
        │
        │ 3. Transmit over network
        │    ⚠️ Can be intercepted
        ▼
┌─────────────────────────────┐
│  NETWORK (Hostile)          │
│  Packet: {                  │
│    encrypted: "9f3a2e..."   │ ← Eavesdropper sees this
│  }                          │    (Useless without key)
└─────────────────────────────┘
        │
        │ 4. Server receives
        ▼
[SERVER - UNTRUSTED]
        │
        │ 5. Store & relay
        │    (Still encrypted)
        ▼
┌─────────────────────────────┐
│ Message History (DB)        │
│ [                           │
│   { encrypted: "9f3a2e..." }│ ← Hacker steals this
│ ]                           │    (Still encrypted!)
└─────────────────────────────┘
        │
        │ 6. Broadcast to all users
        ▼
[USER B DEVICE - TRUSTED]
        │
        │ 7. Receives ciphertext
        ▼
    ┌─────────────────────┐
    │ Decryption Key      │
    │                     │
    │ Correct:            │
    │ "operation2024"     │ → ✓ "Attack at dawn"
    │                     │
    │ Wrong:              │
    │ "wrongpass"         │ → ✗ Gibberish / Error
    │                     │
    │ No key:             │
    │ (blank)             │ → 🔒 Encrypted message
    └─────────────────────┘
```

### Key Management Security

```
┌─────────────────────────────────────────────────────────┐
│             KEY LIFECYCLE (Security View)                │
└─────────────────────────────────────────────────────────┘

1. KEY GENERATION (User Responsibility)
   ┌─────────────────────────────┐
   │ User creates key:           │
   │ "mySecureKey123!@#"         │
   │                             │
   │ Best Practice:              │
   │ • 16-32 characters          │
   │ • Mix of letters/numbers    │
   │ • Random generation         │
   └─────────────────────────────┘
         │
         │ ⚠️ NEVER transmitted to server
         ▼
2. KEY STORAGE (Client Memory Only)
   ┌─────────────────────────────┐
   │ JavaScript Variable         │
   │ let currentKey = "..."      │
   │                             │
   │ ✓ In-memory only            │
   │ ✗ No localStorage           │
   │ ✗ No cookies                │
   │ ✗ No server transmission    │
   └─────────────────────────────┘
         │
         │ Used for encryption/decryption
         ▼
3. KEY USAGE (Cryptographic Operations)
   ┌─────────────────────────────┐
   │ Encryption:                 │
   │ plaintext + key → cipher    │
   │                             │
   │ Decryption:                 │
   │ cipher + key → plaintext    │
   │                             │
   │ ✓ All operations local      │
   └─────────────────────────────┘
         │
         │ User can change key anytime
         ▼
4. KEY ROTATION (User Initiated)
   ┌─────────────────────────────┐
   │ User sets new key:          │
   │ "newSecureKey456!@#"        │
   │                             │
   │ • Old messages re-decrypt   │
   │ • New key for new messages  │
   │ • No server notification    │
   └─────────────────────────────┘
         │
         │ On browser close/refresh
         ▼
5. KEY DESTRUCTION (Automatic)
   ┌─────────────────────────────┐
   │ Key erased from memory      │
   │                             │
   │ ✓ No persistence            │
   │ ✓ Must re-enter on reload   │
   │ ✓ Perfect forward secrecy   │
   └─────────────────────────────┘
```

---

## Threat Model & Security Analysis

### Threats Mitigated ✅

1. **Network Eavesdropping (Passive Attack)**
   - Attacker intercepts network traffic
   - **Protection:** Only encrypted ciphertext visible
   - **Residual Risk:** None (without key)

2. **Man-in-the-Middle (Active Attack)**
   - Attacker intercepts and modifies traffic
   - **Protection:** Modified ciphertext decrypts to garbage
   - **Note:** HTTPS/WSS provides additional integrity

3. **Server Compromise (Honest-but-Curious)**
   - Malicious admin or hacked server
   - **Protection:** Server never has keys or plaintext
   - **Residual Risk:** Metadata exposure (usernames, timestamps)

4. **Database Breach**
   - Attacker steals message history
   - **Protection:** All stored messages encrypted
   - **Residual Risk:** None (without keys)

5. **Replay Attacks**
   - Attacker resends old encrypted messages
   - **Protection:** Timestamps provide context
   - **Enhancement:** Can add nonces/sequence numbers

### Threats Not Fully Mitigated ⚠️

1. **Client-Side Compromise**
   - Malware on user's device
   - **Risk:** Can steal key from memory or log keystrokes
   - **Mitigation:** User responsibility (antivirus, secure devices)

2. **Social Engineering**
   - Attacker tricks user into sharing key
   - **Risk:** Legitimate decryption with stolen key
   - **Mitigation:** User education, out-of-band key sharing

3. **Endpoint Security**
   - Compromised browser or OS
   - **Risk:** Key theft, plaintext exposure
   - **Mitigation:** Device security best practices

4. **Metadata Analysis**
   - Traffic analysis reveals communication patterns
   - **Risk:** Who talks to whom, when, how often
   - **Mitigation:** Future: onion routing, padding

### Security Assumptions

The system's security relies on:

1. ✅ **Strong Cipher:** RCN cipher is cryptographically sound
2. ✅ **Secret Keys:** Users keep encryption keys secret
3. ✅ **Client Integrity:** User's device is not compromised
4. ✅ **Proper Usage:** Users choose strong, unique keys
5. ⚠️ **Out-of-Band Key Exchange:** Keys shared securely (not over chat)

---

## Security Best Practices for Users

### DO ✅

- **Use strong encryption keys** (minimum 16 characters)
- **Share keys through secure channels** (phone call, in-person, encrypted email)
- **Change keys regularly** for ongoing conversations
- **Use different keys** for different groups/conversations
- **Verify recipient identity** before sharing sensitive information
- **Keep your device secure** (antivirus, updates, strong passwords)

### DON'T ❌

- **Don't share keys over the chat system itself**
- **Don't use weak keys** (dictionary words, "password123")
- **Don't reuse keys** across different applications
- **Don't save keys** in plaintext files
- **Don't trust public/shared computers** for sensitive chats
- **Don't assume deleted messages are unrecoverable** (recipients may have copies)

---

## Conclusion

The RCN Secure Message Exchange System implements a **defense-in-depth architecture** with clear trust boundaries:

- **Trusted Zone (Clients):** Handles all sensitive operations (encryption, key storage)
- **Untrusted Zone (Network + Server):** Only sees encrypted data

This design ensures that **even if the network is monitored and the server is compromised, communications remain confidential** as long as encryption keys are kept secret by users.

The architecture demonstrates practical application of the **zero-knowledge principle** in secure messaging systems, similar to production systems like Signal and WhatsApp, but implemented for educational purposes with a custom cipher.

**Key Takeaway:** Security is achieved through client-side encryption and key isolation, not through hiding the server or network infrastructure.
