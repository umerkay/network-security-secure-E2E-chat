from flask import Flask, request, jsonify, render_template, session, redirect, url_for
from flask_socketio import SocketIO, emit
import secrets
from datetime import datetime
from rcncipher import encrypt, decrypt

app = Flask(__name__)
app.config['SECRET_KEY'] = secrets.token_hex(16)
socketio = SocketIO(app, cors_allowed_origins="*")

# Hardcoded user accounts (username: password)
USERS = {
    'umer.khan': 'password123',
    'shayan.khan': 'password456',
    'abdul.moiz': 'password789'
}

# Store active users and message history
active_users = {}
message_history = []
def text_to_128_bit_hex_chunks(text):
    # Convert text to bytes
    text_bytes = text.encode('utf-8')

    # Calculate the number of 128-bit chunks
    num_chunks = (len(text_bytes) + 15) // 16

    # Pad the text_bytes to make its length a multiple of 16 bytes
    padded_bytes = text_bytes.ljust(num_chunks * 16, b'\0')

    # Divide the padded bytes into 128-bit chunks
    chunks = [padded_bytes[i:i+16] for i in range(0, len(padded_bytes), 16)]

    # Convert each chunk to hexadecimal representation
    hex_chunks = [chunk.hex() for chunk in chunks]
    # print(hex_chunks)
    return hex_chunks

def text_to_hex(text):
    # Convert text to bytes
    text_bytes = text.encode('utf-8')

    # Convert bytes to hexadecimal representation
    hex_representation = text_bytes.hex()

    return hex_representation

def hex_to_text(hex_string):
    # Convert hexadecimal string to bytes
    try:
        byte_string = bytes.fromhex(hex_string)
        return byte_string.decode('utf-8', errors='ignore').rstrip('\x00')
    except:
        return ""

def encrypt_message(message, key):
    """Encrypt message using RCN cipher"""
    key_hex = text_to_hex(key)
    chunks = text_to_128_bit_hex_chunks(message)
    ciphertext = ''.join(encrypt(chunk, key_hex) for chunk in chunks)
    return ciphertext

def decrypt_message(ciphertext, key):
    """Decrypt message using RCN cipher"""
    key_hex = text_to_hex(key)
    decrypted_chunks = [hex_to_text(decrypt(ciphertext[i:i+32], key_hex)) for i in range(0, len(ciphertext), 32)]
    decrypted_text = ''.join(decrypted_chunks)
    return decrypted_text

# ============= WEB ROUTES =============

@app.route('/')
def index():
    if 'username' in session:
        return render_template('chat.html', username=session['username'])
    return redirect(url_for('login'))

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        
        if username in USERS and USERS[username] == password:
            session['username'] = username
            return redirect(url_for('index'))
        else:
            return render_template('login.html', error='Invalid credentials')
    
    return render_template('login.html')

@app.route('/logout')
def logout():
    username = session.get('username')
    if username:
        session.pop('username', None)
        if username in active_users:
            active_users.pop(username, None)
    return redirect(url_for('login'))

@app.route('/demo')
def demo():
    """Original demo page"""
    return app.send_static_file('index.html')

#allow cors
@app.after_request
def after_request(response):
    response.headers.add('Access-Control-Allow-Origin', '*')
    response.headers.add('Access-Control-Allow-Headers', 'Content-Type,Authorization')
    response.headers.add('Access-Control-Allow-Methods', 'GET,PUT,POST,DELETE')
    return response

@app.route('/encrypt', methods=['POST'])
def encrypt_endpoint():
    data = request.get_json()
    text = data.get('text')
    key = data.get('key')

    key = text_to_hex(key)

    if text is None or key is None:
        return jsonify({'error': 'Text and key are required.'}), 400
    
    chunks = text_to_128_bit_hex_chunks(text)
    # Encrypt each 128-bit chunk
    ciphertext = ''.join(encrypt(chunk, key) for chunk in chunks)

    # print("Ciphertext:", ciphertext)
    # encrypted_text = encrypt(text, key)
    return jsonify({'encrypted_text': ciphertext}), 200

@app.route('/decrypt', methods=['POST'])
def decrypt_endpoint():
    data = request.get_json()
    encrypted_text = data.get('encrypted_text')
    key = data.get('key')

    key = text_to_hex(key)

    if encrypted_text is None or key is None:
        return jsonify({'error': 'Encrypted text and key are required.'}), 400
    
    print(encrypted_text, key)
    
    decrypted_chunks = [hex_to_text(decrypt(encrypted_text[i:i+32], key)) for i in range(0, len(encrypted_text), 32)]
    decrypted_text = ''.join(decrypted_chunks)
    # decrypted_text = decrypt(encrypted_text, key)
    return jsonify({'decrypted_text': decrypted_text}), 200

# ============= WEBSOCKET EVENTS =============

@socketio.on('connect')
def handle_connect():
    username = session.get('username')
    if username:
        active_users[request.sid] = username
        emit('user_list', list(set(active_users.values())), broadcast=True)
        
        # Send recent message history to newly connected user
        emit('message_history', message_history[-50:])  # Last 50 messages

@socketio.on('disconnect')
def handle_disconnect():
    username = active_users.pop(request.sid, None)
    if username:
        emit('user_list', list(set(active_users.values())), broadcast=True)

@socketio.on('send_message')
def handle_message(data):
    username = session.get('username')
    if not username:
        return
    
    message = data.get('message', '')
    encryption_key = data.get('key', 'default-key-32chars-padding!!')
    
    if not message.strip():
        return
    
    # Encrypt the message
    encrypted_message = encrypt_message(message, encryption_key)
    
    # Store message with timestamp
    message_data = {
        'username': username,
        'message': message,  # Store plaintext for display
        'encrypted': encrypted_message,
        'timestamp': datetime.now().strftime('%H:%M'),
        'key_used': len(encryption_key) > 0
    }
    
    message_history.append(message_data)
    
    # Broadcast to all users
    emit('new_message', message_data, broadcast=True)

@socketio.on('request_decrypt')
def handle_decrypt(data):
    encrypted_text = data.get('encrypted')
    key = data.get('key', 'default-key-32chars-padding!!')
    
    try:
        decrypted = decrypt_message(encrypted_text, key)
        emit('decrypted_message', {'encrypted': encrypted_text, 'decrypted': decrypted})
    except Exception as e:
        emit('decrypted_message', {'encrypted': encrypted_text, 'decrypted': f'[Decryption failed: {str(e)}]'})

# ============= START SERVER =============

if __name__ == '__main__':
    print("\n" + "="*60)
    print("🔒 RCN Secure Message Exchange System")
    print("="*60)
    print("\nTest Accounts:")
    print("  • umer.khan     → password123")
    print("  • shayan.khan   → password456")
    print("  • abdul.moiz    → password789")
    print("\nEndpoints:")
    print("  • http://0.0.0.0:5000/       → Secure Chat (login required)")
    print("  • http://0.0.0.0:5000/demo   → Basic Encrypt/Decrypt Demo")
    print("\nLocal network users can connect using your IP address")
    print("="*60 + "\n")
    
    socketio.run(app, host='0.0.0.0', port=5000, debug=True, allow_unsafe_werkzeug=True)
