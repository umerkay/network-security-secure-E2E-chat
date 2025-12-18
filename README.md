# Network Security Project Fall 2025

## RCN CIPHER

```
Muhammad Umer Khan
Muhammad Shayaan Khan Niazi
Abdul Moiz
```

#### CONFIDENTIALITY

```
Confidentiality is a fundamental security service that ensures
that information is not disclosed to unauthorized individuals,
entities, or processes.
```

```
Choosing confidentiality as a security service was driven by the
mathematical concepts underlying encryption algorithms. The
principles of diffusion, confusion, and elegant Feistel structures
intrigued us more than other security services, inspiring our
focus on safeguarding sensitive information through encryption.
```

## About RCN

**RCN (Rijndael Could Never)** is an improvement of the Twofish cipher, implementing a custom Feistel structure with:
- Zigzag transposition for added complexity
- Matrix LU Substitution using key-dependent matrices
- 128-bit encryption with enhanced key scheduling
- 16 rounds of encryption with custom S-box and MDS transformations

## Real-World Application

This project implements a **Secure Message Exchange System** that demonstrates how custom encryption protects data transmitted over potentially insecure networks. The system addresses privacy concerns in modern digital communication by providing:

- **End-to-end encryption** using the RCN cipher
- **Real-time messaging** over WebSocket protocol
- **Multi-user support** with authentication
- **Local network deployment** for secure organizational communication

This solves the real-world problem of **confidential communication over untrusted networks**, relevant for:
- Corporate internal communications
- Healthcare messaging (HIPAA compliance)
- Educational institutions
- Any scenario requiring secure local network messaging

## How to Run

### Prerequisites

**Python 3.7 or higher** is required.

### Installation

1. **Clone or download this repository**

2. **Install dependencies:**
```bash
pip install -r requirements.txt
```

Or install manually:
```bash
pip install flask flask-socketio numpy
```

### Running the Secure Chat Application

1. **Start the server:**
```bash
python3 server.py
```

The server will start on `http://0.0.0.0:5000` and display:
- Available test accounts
- Server endpoints
- Local network IP address for multi-device access

2. **Access the application:**
   - **Same computer:** Open browser to `http://localhost:5000`
   - **Local network devices:** Use `http://[SERVER_IP]:5000`
     - The server IP will be displayed in the terminal output
     - Example: `http://172.16.10.122:5000`

3. **Login with test accounts:**
   - Username: `umer.khan` → Password: `password123`
   - Username: `shayan.khan` → Password: `password456`
   - Username: `abdul.moiz` → Password: `password789`

4. **Using the secure chat:**
   - Enter a shared encryption key (both sender and receiver must use the same key)
   - Click **"Set Key"** or press **Enter** to activate encryption
   - Messages are encrypted client-side before transmission
   - Only users with the correct key can decrypt messages
   - You can change the key anytime and click "Set Key" to re-decrypt messages

5. **Additional endpoints:**
   - **Basic Encrypt/Decrypt Demo:** `http://localhost:5000/demo`

### Testing Multi-User E2E Encryption

1. Open multiple browser windows/tabs or use different devices on the same network
2. Login with different accounts in each window
3. **Both users must set the SAME encryption key** to communicate
4. Send messages - they will appear encrypted to users without the key
5. Try different keys to verify that wrong keys cannot decrypt messages

### Alternative: Command Line Tools

**Command Line Encryption:**
```bash
python3 main_file.py
```

**Brute Force Demonstration:**
```bash
python3 bruteforce.py
```

## Project Structure

- `server.py` - Main Flask+SocketIO server (chat + API endpoints)
- `templates/` - HTML templates for chat application
  - `chat.html` - Main chat interface
  - `login.html` - Login page
- `static/` - Static files (original demo)
  - `index.html` - Basic encryption/decryption GUI
  - `index.css` - Styling for demo
- `rcncipher.py` - Core RCN cipher implementation
- `main_file.py` - Command-line utility
- `bruteforce.py` - Brute force attack demonstration

## Security Features

- **128-bit key length** providing 2¹²⁸ possible key combinations
- **Feistel structure** with 16 rounds
- **Key-dependent S-boxes** for enhanced security
- **Zigzag transposition** for additional confusion
- **Matrix LU substitution** using expanded keys
- **Pseudo-Hadamard Transform (PHT)** for diffusion

---

*For legal reasons: Rijndael probably could.*
