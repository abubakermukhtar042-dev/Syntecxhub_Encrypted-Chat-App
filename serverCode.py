import socket
import threading
import base64
import logging
from Crypto.Cipher import AES
from Crypto.Util.Padding import unpad

# Setup an automatic diary to log messages
logging.basicConfig(
    filename='chat_server.log', 
    level=logging.INFO,
    format='%(asctime)s - %(message)s'
)

# The pre-shared master password (Must be exactly 32 bytes for AES-256)
KEY = b'12345678901234567890123456789012' 

def decrypt_message(enc_msg_b64):
    # 1. Decode the network-safe text back into raw computer bytes
    encrypted_data_with_iv = base64.b64decode(enc_msg_b64)
    
    # 2. Slice off the first 16 bytes to get the IV, the rest is the message
    iv = encrypted_data_with_iv[:16] 
    encrypted_data = encrypted_data_with_iv[16:]
    
    # 3. Build the decryption engine using the KEY and the extracted IV
    cipher = AES.new(KEY, AES.MODE_CBC, iv)
    
    # 4. Unscramble, remove the filler padding, and translate back to human text
    decrypted = unpad(cipher.decrypt(encrypted_data), AES.block_size)
    return decrypted.decode('utf-8')

def handle_client(conn, addr):
    print(f"[+] Connected by {addr}")
    logging.info(f"Connected by {addr}")
    
    while True:
        try:
            # Wait to receive data from this specific user
            data = conn.recv(2048)
            if not data:
                break # Break the loop if the user disconnects
            
            # Translate the raw network bytes into a standard string
            enc_str = data.decode('utf-8')
            print(f"[{addr}] Encrypted data received: {enc_str}")
            
            # Unscramble the message
            decrypted_text = decrypt_message(enc_str)
            
            # Print to screen and write to the log file
            log_msg = f"Message from {addr}: {decrypted_text}"
            print(f"[{addr}] AFTER Decryption: {decrypted_text}")
            logging.info(log_msg)
            
        except Exception as e:
            print(f"[-] Error handling {addr}: {e}")
            break
            
    conn.close()
    print(f"[-] Disconnected by {addr}")
    logging.info(f"Disconnected by {addr}")

def start_server():
    # Setup the network connection tool
    server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server_socket.bind(('0.0.0.0', 5000))
    server_socket.listen(5) # Allow up to 5 people in the waiting room
    print("Server listening on port 5000...")
    
    while True:
        # Wait for a new user to knock on the door
        conn, addr = server_socket.accept()
        
        # Create a separate thread (clone) to handle this specific user
        client_thread = threading.Thread(target=handle_client, args=(conn, addr))
        client_thread.start()

if __name__ == "__main__":
    start_server()
