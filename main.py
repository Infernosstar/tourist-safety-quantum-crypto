from pqcrypto.sign import ml_dsa_44
import json
from web3 import Web3
import os
from solcx import compile_standard, install_solc, set_solc_version
import qrcode
from PIL import Image
import sys
class TouristSafetySystem:
    def __init__(self, ganache_url="http://127.0.0.1:7545"):
        self.ganache_url = ganache_url
        self.w3 = None
        self.contract = None
        self.account = None
        self.public_key = None
        self.secret_key = None
        
        # Generate Dilithium keypair
        self.generate_keys()
    
    def generate_keys(self):
        """Generate Dilithium keypair"""
        print("Generating Dilithium keypair...")
        self.public_key, self.secret_key = ml_dsa_44.generate_keypair()
        print(f"✅ Public key length: {len(self.public_key)} bytes")
        print(f"✅ Secret key length: {len(self.secret_key)} bytes")
    
    def connect_to_blockchain(self):
        """Connect to Ethereum blockchain"""
        try:
            self.w3 = Web3(Web3.HTTPProvider(self.ganache_url))
            if self.w3.is_connected():
                print("✅ Connected to Ethereum blockchain")
                self.account = self.w3.eth.accounts[0]
                self.w3.eth.default_account = self.account
                print(f"✅ Using account: {self.account}")
                return True
            else:
                print("❌ Failed to connect to Ethereum blockchain")
                return False
        except Exception as e:
            print(f"❌ Connection error: {e}")
            return False
    
    def compile_contract(self):
        """Compile the optimized smart contract"""
        try:
            # Optimized contract source
            contract_source = """
// SPDX-License-Identifier: MIT
pragma solidity ^0.8.0;

contract TouristSafety {
    struct TouristRecord {
        bytes32 messageHash;
        bytes signature;  // Using bytes instead of string for efficiency
        uint256 timestamp;
        address submitter;
    }
    
    TouristRecord[] public touristRecords;
    
    event TouristIDLogged(uint256 indexed recordId, bytes32 messageHash, address submitter);
    
    function logTouristID(bytes32 _messageHash, bytes calldata _signature) public {
        uint256 recordId = touristRecords.length;
        touristRecords.push(TouristRecord({
            messageHash: _messageHash,
            signature: _signature,
            timestamp: block.timestamp,
            submitter: msg.sender
        }));
        
        emit TouristIDLogged(recordId, _messageHash, msg.sender);
    }
    
    function getRecordCount() public view returns (uint256) {
        return touristRecords.length;
    }
    
    function getRecord(uint256 _index) public view returns (
        bytes32 messageHash,
        bytes memory signature,
        uint256 timestamp,
        address submitter
    ) {
        require(_index < touristRecords.length, "Record does not exist");
        TouristRecord memory record = touristRecords[_index];
        return (record.messageHash, record.signature, record.timestamp, record.submitter);
    }
}
"""
            
            print("Compiling optimized smart contract...")
            compiled_sol = compile_standard({
                "language": "Solidity",
                "sources": {"TouristSafety.sol": {"content": contract_source}},
                "settings": {
                    "outputSelection": {
                        "*": {"*": ["abi", "metadata", "evm.bytecode", "evm.sourceMap"]}
                    }
                }
            }, solc_version="0.8.0")
            
            # Extract ABI and Bytecode
            contract_interface = compiled_sol["contracts"]["TouristSafety.sol"]["TouristSafety"]
            abi = contract_interface["abi"]
            bytecode = contract_interface["evm"]["bytecode"]["object"]
            
            # Save to files
            with open("contract_abi.json", "w") as f:
                json.dump(abi, f, indent=2)
            
            with open("contract_bytecode.txt", "w") as f:
                f.write(bytecode)
            
            print("✅ Optimized smart contract compiled successfully!")
            return abi, bytecode
            
        except Exception as e:
            print(f"❌ Error compiling contract: {e}")
            return None, None
    
    def deploy_contract(self, abi, bytecode):
        """Deploy the smart contract to blockchain with sufficient gas"""
        try:
            # Create contract
            Contract = self.w3.eth.contract(abi=abi, bytecode=bytecode)
            
            # Deploy with sufficient gas
            tx_hash = Contract.constructor().transact({
                'from': self.account,
                'gas': 4000000  # Increased gas limit
            })
            
            # Wait for deployment
            tx_receipt = self.w3.eth.wait_for_transaction_receipt(tx_hash)
            contract_address = tx_receipt.contractAddress
            
            print(f"✅ Contract deployed at address: {contract_address}")
            
            # Create contract instance
            self.contract = self.w3.eth.contract(
                address=contract_address,
                abi=abi
            )
            
            return contract_address
            
        except Exception as e:
            print(f"❌ Error deploying contract: {e}")
            return None
    
    def create_tourist_id(self, tourist_data):
        """Create a tourist ID and sign it"""
        # Convert data to JSON string
        message = json.dumps(tourist_data, sort_keys=True).encode()
        
        # Hash the message
        message_hash = self.w3.keccak(message)
        
        # Sign with Dilithium
        signature = ml_dsa_44.sign(self.secret_key, message)
        
        print(f"✅ Tourist ID created and signed")
        print(f"Message: {tourist_data}")
        print(f"Message hash: {message_hash.hex()}")
        print(f"Signature length: {len(signature)} bytes")
        
        return message, message_hash, signature
    
    def verify_signature(self, message, signature, public_key=None):
        """Verify a Dilithium signature"""
        if public_key is None:
            public_key = self.public_key
        
        try:
            result = ml_dsa_44.verify(public_key, message, signature)
            print(f"✅ Signature verification: {result}")
            return result
        except Exception as e:
            print(f"❌ Signature verification failed: {e}")
            return False
    
    def log_to_blockchain(self, message_hash, signature):
        """Log the signed data to blockchain with sufficient gas"""
        try:
            # Convert signature to bytes (not hex string)
            # The optimized contract expects bytes, not string
            
            # Call contract function with sufficient gas
            tx_hash = self.contract.functions.logTouristID(
                message_hash,
                signature  # Pass as bytes directly
            ).transact({
                'from': self.account,
                'gas': 5000000  # Increased gas limit for large signatures
            })
            
            # Wait for transaction
            receipt = self.w3.eth.wait_for_transaction_receipt(tx_hash)
            
            print(f"✅ Transaction successful: {receipt.transactionHash.hex()}")
            
            # Get the record count to find our new record
            record_count = self.contract.functions.getRecordCount().call()
            new_record_id = record_count - 1
            
            print(f"✅ Record stored with ID: {new_record_id}")
            
            return new_record_id, receipt.transactionHash.hex()
            
        except Exception as e:
            print(f"❌ Error logging to blockchain: {e}")
            return None, None
    
    def retrieve_from_blockchain(self, record_id):
        """Retrieve a record from blockchain"""
        try:
            record = self.contract.functions.getRecord(record_id).call()
            
            print(f"✅ Record retrieved:")
            print(f"  Message hash: {record[0].hex()}")
            print(f"  Signature length: {len(record[1])} bytes")
            print(f"  Timestamp: {record[2]}")
            print(f"  Submitter: {record[3]}")
            
            return record
            
        except Exception as e:
            print(f"❌ Error retrieving record: {e}")
            return None
    def generate_qr_code(self, data, filename="tourist_qr.png"):
            """Generate a QR code with the provided data"""
            try:
                # Create QR code
                qr = qrcode.QRCode(
                    version=1,
                    error_correction=qrcode.constants.ERROR_CORRECT_L,
                    box_size=10,
                    border=4,
                )
                
                qr.add_data(data)
                qr.make(fit=True)
                
                # Create an image from the QR Code instance
                img = qr.make_image(fill_color="black", back_color="white")
                
                # Save the image
                img.save(filename)
                
                print(f"✅ QR code generated: {filename}")
                return filename
                
            except Exception as e:
                print(f"❌ Error generating QR code: {e}")
                return None
def main():
    # Initialize the system
    system = TouristSafetySystem()
    
    # Connect to blockchain
    if not system.connect_to_blockchain():
        print("Please make sure Ganache is running on http://127.0.0.1:7545")
        return
    
    # Compile and deploy new contract with optimized code
    abi, bytecode = system.compile_contract()
    if abi and bytecode:
        contract_address = system.deploy_contract(abi, bytecode)
    else:
        print("❌ Contract compilation failed. Exiting.")
        return
    
    if not system.contract:
        print("❌ No contract available. Exiting.")
        return
    
    # Create sample tourist data
    tourist_data = {
        "name": "Khush Katariya",
        "passport_no": "X1234567",
        "itinerary": ["Aizawl", "Champhai", "Reiek"],
        "emergency_contact": "+91-9876543210"
    }
    
    # Create and sign tourist ID
    message, message_hash, signature = system.create_tourist_id(tourist_data)
    
    # Verify the signature
    system.verify_signature(message, signature)
    
    # Log to blockchain with sufficient gas
    record_id, tx_hash = system.log_to_blockchain(message_hash, signature)
    
    if record_id is not None:
        # Retrieve from blockchain to verify
        system.retrieve_from_blockchain(record_id)
        
        # Create data for QR code
        qr_data = {
            "contract_address": contract_address,
            "record_id": record_id,
            "transaction_hash": tx_hash,
            "public_key": system.public_key.hex(),
            "message_hash": message_hash.hex()
        }
        
        # Generate QR code
        system.generate_qr_code(json.dumps(qr_data))
        
        print("\n🎉 System completed successfully!")
        print("Data successfully logged to blockchain!")

if __name__ == "__main__":
    main()