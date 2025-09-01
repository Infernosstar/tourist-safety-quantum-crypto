#!/usr/bin/env python3
"""
Test script to show what verify_qr.py expects and create sample data
"""
import json
import os

def show_requirements():
    """Show what the verification script needs"""
    print("🔧 VERIFY_QR.PY REQUIREMENTS:")
    print("="*50)
    
    print("\n1️⃣ COMMAND LINE USAGE:")
    print("   python verify_qr.py <qr_image_file.png>")
    print("   Example: python verify_qr.py tourist_qr.png")
    
    print("\n2️⃣ REQUIRED FILES:")
    files_needed = [
        "contract_abi.json",
        "QR code image (PNG/JPG)",
        "Running Ganache blockchain"
    ]
    
    for i, file in enumerate(files_needed, 1):
        exists = "✅" if check_file_exists(file) else "❌"
        print(f"   {exists} {file}")
    
    print("\n3️⃣ EXPECTED QR CODE DATA FORMAT:")
    sample_qr_data = {
        "contract_address": "0x1234567890123456789012345678901234567890",
        "record_id": 0,
        "transaction_hash": "0xabcdef1234567890abcdef1234567890abcdef1234567890abcdef1234567890",
        "public_key": "a1b2c3d4e5f6...",  # Hex string of public key
        "message_hash": "0x9876543210987654321098765432109876543210987654321098765432109876"
    }
    
    print("   Expected JSON structure in QR code:")
    print(json.dumps(sample_qr_data, indent=4))
    
    print("\n4️⃣ REQUIRED PACKAGES:")
    packages = [
        "pyzbar (for QR decoding)",
        "opencv-python (for image processing)",
        "web3 (for blockchain interaction)",
        "pqcrypto (for signature verification)",
        "PIL (for image handling)"
    ]
    
    for pkg in packages:
        print(f"   📦 {pkg}")
    
    print("\n5️⃣ BLOCKCHAIN REQUIREMENTS:")
    print("   🔗 Ganache running on http://127.0.0.1:7545")
    print("   📄 Smart contract deployed")
    print("   🏠 Contract ABI file available")
    
    print("\n6️⃣ STEP-BY-STEP PROCESS:")
    steps = [
        "1. Run main.py to create tourist record and QR code",
        "2. Ensure Ganache is still running",
        "3. Run: python verify_qr.py tourist_qr.png",
        "4. Script will decode QR and verify against blockchain"
    ]
    
    for step in steps:
        print(f"   {step}")

def check_file_exists(filename):
    """Check if required files exist"""
    if filename == "contract_abi.json":
        return os.path.exists("contract_abi.json")
    elif filename == "QR code image (PNG/JPG)":
        return any(os.path.exists(f) for f in ["tourist_qr.png", "tourist_id_qr.png", "tourist_qr_hash.png"])
    elif filename == "Running Ganache blockchain":
        # This would require a network check, returning False for now
        return False
    return False

def create_sample_contract_abi():
    """Create a sample contract ABI if it doesn't exist"""
    if not os.path.exists("contract_abi.json"):
        print("\n🔧 Creating sample contract_abi.json...")
        
        sample_abi = [
            {
                "inputs": [
                    {"name": "_messageHash", "type": "bytes32"},
                    {"name": "_signature", "type": "string"}
                ],
                "name": "logTouristID",
                "outputs": [],
                "stateMutability": "nonpayable",
                "type": "function"
            },
            {
                "inputs": [{"name": "", "type": "uint256"}],
                "name": "touristRecords",
                "outputs": [
                    {"name": "messageHash", "type": "bytes32"},
                    {"name": "signature", "type": "string"},
                    {"name": "timestamp", "type": "uint256"},
                    {"name": "submitter", "type": "address"}
                ],
                "stateMutability": "view",
                "type": "function"
            },
            {
                "inputs": [{"name": "_index", "type": "uint256"}],
                "name": "getRecord",
                "outputs": [
                    {
                        "components": [
                            {"name": "messageHash", "type": "bytes32"},
                            {"name": "signature", "type": "string"},
                            {"name": "timestamp", "type": "uint256"},
                            {"name": "submitter", "type": "address"}
                        ],
                        "name": "",
                        "type": "tuple"
                    }
                ],
                "stateMutability": "view",
                "type": "function"
            },
            {
                "inputs": [],
                "name": "getRecordCount",
                "outputs": [{"name": "", "type": "uint256"}],
                "stateMutability": "view",
                "type": "function"
            }
        ]
        
        with open("contract_abi.json", "w") as f:
            json.dump(sample_abi, f, indent=2)
        
        print("✅ Created contract_abi.json")

def test_qr_decoding():
    """Test if QR decoding works"""
    print("\n🧪 TESTING QR DECODING...")
    
    # Look for existing QR files
    qr_files = []
    for filename in os.listdir("."):
        if filename.endswith((".png", ".jpg", ".jpeg")) and "qr" in filename.lower():
            qr_files.append(filename)
    
    if qr_files:
        print(f"📱 Found QR files: {qr_files}")
        
        # Test decoding the first QR file
        try:
            from pyzbar import pyzbar
            import cv2
            
            img = cv2.imread(qr_files[0])
            decoded_objects = pyzbar.decode(img)
            
            if decoded_objects:
                data = decoded_objects[0].data.decode('utf-8')
                print(f"✅ Successfully decoded QR: {qr_files[0]}")
                print(f"📄 Data preview: {data[:100]}...")
                
                try:
                    json_data = json.loads(data)
                    print("✅ QR contains valid JSON")
                    print("🔑 Keys found:", list(json_data.keys()))
                except json.JSONDecodeError:
                    print("❌ QR data is not valid JSON")
            else:
                print(f"❌ No QR code found in {qr_files[0]}")
                
        except ImportError as e:
            print(f"❌ Missing packages for QR decoding: {e}")
    else:
        print("❌ No QR code files found")
        print("💡 Run main.py first to generate QR codes")

if __name__ == "__main__":
    show_requirements()
    create_sample_contract_abi()
    test_qr_decoding()
    
    print("\n" + "="*50)
    print("🚀 NEXT STEPS:")
    print("1. Start Ganache: ganache-cli")
    print("2. Run: python main.py")
    print("3. Run: python verify_qr.py tourist_qr.png")
    print("="*50)
