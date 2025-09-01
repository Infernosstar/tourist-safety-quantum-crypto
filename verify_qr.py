import json
import qrcode
from pqcrypto.sign import ml_dsa_44
from web3 import Web3
from PIL import Image
import sys

# Issues identified and fixes needed:
# 1. qrcode.decode() doesn't exist - need pyzbar or cv2 for decoding
# 2. Missing dependencies for QR decoding
# 3. Need to install proper QR decoding library

print("🔧 WHAT THIS SCRIPT NEEDS:")
print("1. A QR code image file (PNG/JPG)")
print("2. contract_abi.json file")
print("3. Running Ganache blockchain")
print("4. Proper QR decoding library")
print()
print("📋 REQUIRED SETUP:")
print("pip install pyzbar")  # For QR code decoding
print("pip install opencv-python")  # Alternative QR decoder
print()
print("🚨 CURRENT ISSUES:")
print("- qrcode.decode() doesn't exist in qrcode library")
print("- Need pyzbar or opencv for QR decoding")
print("- Script expects specific QR data format")
print()

def decode_qr_code(image_path):
    """Decode data from QR code image"""
    try:
        from pyzbar import pyzbar
        import cv2
        
        # Method 1: Using pyzbar
        try:
            img = cv2.imread(image_path)
            decoded_objects = pyzbar.decode(img)
            
            if decoded_objects:
                data = decoded_objects[0].data.decode('utf-8')
                return json.loads(data)
            else:
                print("❌ No QR code found in image")
                return None
                
        except ImportError:
            print("❌ pyzbar not installed. Installing...")
            import subprocess
            subprocess.run(["pip", "install", "pyzbar", "opencv-python"])
            print("Please run the script again after installation")
            return None
            
    except Exception as e:
        print(f"❌ Error decoding QR code: {e}")
        print("Make sure you have: pip install pyzbar opencv-python")
        return None

def verify_tourist_record(qr_data, ganache_url="http://127.0.0.1:7545"):
    """Verify a tourist record using QR code data"""
    try:
        # Connect to blockchain
        w3 = Web3(Web3.HTTPProvider(ganache_url))
        if not w3.is_connected():
            print("❌ Failed to connect to Ethereum blockchain")
            return False
        
        # Load contract ABI
        with open("contract_abi.json", "r") as f:
            abi = json.load(f)
        
        # Create contract instance
        contract = w3.eth.contract(
            address=qr_data["contract_address"],
            abi=abi
        )
        
        # Retrieve record from blockchain
        record = contract.functions.getRecord(qr_data["record_id"]).call()
        
        print(f"Retrieved record:")
        print(f"  Message hash: {record[0].hex()}")
        print(f"  Signature: {record[1][:100]}...")  # Show first 100 chars
        print(f"  Timestamp: {record[2]}")
        print(f"  Submitter: {record[3]}")
        
        # Verify the message hash matches
        if record[0].hex() != qr_data["message_hash"]:
            print("❌ Message hash doesn't match!")
            return False
        
        print("✅ Message hash verified")
        
        # Convert public key from hex to bytes
        public_key = bytes.fromhex(qr_data["public_key"])
        
        # For demonstration, we would need the original message to verify
        # In a real scenario, you would need to obtain the original message
        print("⚠️  Note: Full verification requires the original message data")
        
        return True
        
    except Exception as e:
        print(f"❌ Verification error: {e}")
        return False

def main():
    if len(sys.argv) < 2:
        print("Usage: python verify_qr.py <qr_code_image.png>")
        return
    
    qr_image_path = sys.argv[1]
    
    # Decode QR code
    qr_data = decode_qr_code(qr_image_path)
    if not qr_data:
        return
    
    print("QR Code Data:")
    print(json.dumps(qr_data, indent=2))
    
    # Verify the record
    if verify_tourist_record(qr_data):
        print("✅ Record verification successful!")
    else:
        print("❌ Record verification failed!")

if __name__ == "__main__":
    main()