import socket
import base64
from Crypto.Cipher import AES
from Crypto.Util.Padding import pad
from Crypto.Random import get_random_bytes

# The pre-shared master password (Must match the server exactly)
KEY = b'12345678901234567890123456789012'

def encrypt_message(msg):
    # 1. Generate a new, completely random 16-byte IV for this specific message
    iv = get_random_bytes(16) 
    
    # 2. Build the encryption engine
    cipher = AES.new(KEY, AES.MODE_CBC, iv)
    
    # 3. Translate the human text to raw bytes, and add filler padding to fit AES rules
    padded_msg = pad(msg.encode('utf-8'), AES.block_size)
    
    # 4. Scramble the message
    encrypted = cipher.encrypt(padded_msg)
    
    # 5. Glue the IV to the very front of the scrambled message
    final_payload = iv + encrypted
    
    # 6. Wrap it in Base64 text to make it safe to travel over the network
    return base64.b64encode(final_payload).decode('utf-8')

def start_client():
    # Setup the network connection tool
    client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    
    try:
        # Try to dial the server
        client_socket.connect(('192.168.100.122', 5000))
        print("Connected to the secure chat server.")
    except ConnectionRefusedError:
        print("Ensure the server is running first.")
        return

    while True:
        # Ask the user to type a message
        message = input("Enter Message (or type 'exit' to quit): ") 
        
        if message.lower() == 'exit':
            break
            
        if not message.strip():
            continue # Ignore empty messages

        # Scramble the message
        encrypted_msg = encrypt_message(message)
        print(f"Encrypted Message sent: {encrypted_msg}\n")
        
        # Translate the Base64 string back to raw network bytes and send it
        client_socket.sendall(encrypted_msg.encode('utf-8'))
        
    client_socket.close()

if __name__ == "__main__":
    start_client()
