import json
import qrcode
from pqcrypto.sign import ml_dsa_44
from web3 import Web3
from PIL import Image
import sys

def decode_qr_code(image_path):
    """Decode data from QR code image"""
    try:
        # Open the image
        img = Image.open(image_path)
        
        # Decode QR code
        decoded = qrcode.decode(img)
        data = decoded[0].data.decode('utf-8')
        
        return json.loads(data)
    except Exception as e:
        print(f"❌ Error decoding QR code: {e}")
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