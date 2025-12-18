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

Install required dependencies:
```bash
pip install flask flask-socketio numpy
```

### Running the Secure Chat Application

1. **Start the server:**
```bash
python server.py
```

The server will start on `http://0.0.0.0:5000` and display connection information.

2. **Access the application:**
   - **Secure Chat:** `http://localhost:5000` (requires login)
   - **Basic Demo:** `http://localhost:5000/demo` (original encrypt/decrypt tool)
   - **On local network:** Use `http://[YOUR_IP]:5000` (IP shown in terminal)

3. **Login with test accounts:**
   - Username: `umer.khan` Password: `password123`
   - Username: `shayan.khan` Password: `password456`
   - Username: `abdul.moiz` Password: `password789`

4. **Using the chat:**
   - Messages are sent in real-time to all connected users
   - Toggle encryption ON to use RCN cipher
   - Enter a custom encryption key (up to 32 characters)
   - All encrypted messages use 128-bit RCN encryption

### Alternative: Command Line Tools

**Command Line Encryption:**
```bash
python main_file.py
```

**Brute Force Demonstration:**
```bash
python bruteforce.py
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
