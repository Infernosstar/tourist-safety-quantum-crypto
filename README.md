# Tourist Safety System with Quantum-Resistant Cryptography

A comprehensive blockchain-based tourist safety system using **ML-DSA (Dilithium)** quantum-resistant digital signatures and Ethereum smart contracts for secure tourist identity verification.

## 🌟 Features

- **Quantum-Resistant Security**: Uses ML-DSA-44 (Dilithium2 equivalent) for post-quantum cryptographic signatures
- **Blockchain Integration**: Ethereum smart contracts for immutable record storage
- **QR Code Generation**: Generate QR codes containing tourist verification data
- **Record Verification**: Verify tourist records using QR codes and blockchain data
- **Solidity Compilation**: Automatic smart contract compilation and deployment

## 🏗️ Architecture

```
Tourist Data → ML-DSA Signature → Blockchain Storage → QR Code Generation
     ↓
QR Code → Data Extraction → Blockchain Verification → Tourist Validation
```

## 📋 Prerequisites

### System Requirements
- Python 3.8+
- Node.js & npm (for Ganache)
- Git

### Required Python Packages
```bash
pip install pqcrypto web3 py-solc-x qrcode[pil] pyzbar opencv-python
```

### Blockchain Setup
Install Ganache for local Ethereum development:
```bash
npm install -g ganache-cli
```

## 🚀 Quick Start

### 1. Clone the Repository
```bash
git clone <your-repo-url>
cd project_deep
```

### 2. Install Dependencies
```bash
pip install -r requirements.txt
```

### 3. Start Local Blockchain
```bash
ganache-cli --deterministic --accounts 10 --host 0.0.0.0
```

### 4. Run the Main System
```bash
python main.py
```

### 5. Verify QR Codes
```bash
python verify_qr.py tourist_qr.png
```

## 📂 Project Structure

```
project_deep/
├── main.py                 # Main tourist safety system
├── verify_qr.py           # QR code verification script
├── TouristSafety.sol      # Solidity smart contract
├── contract_abi.json     # Contract ABI (auto-generated)
├── contract_bytecode.txt # Contract bytecode (auto-generated)
├── tourist_qr.png        # Generated QR code (example)
├── requirements.txt      # Python dependencies
└── README.md            # This file
```

## 🔧 Usage

### Creating a Tourist Record

1. **Run the main system**:
   ```bash
   python main.py
   ```

2. **Follow the prompts**:
   - Enter contract address (or press Enter to deploy new)
   - The system will generate Dilithium keys
   - Create and sign tourist data
   - Deploy to blockchain
   - Generate QR code

### Verifying a Tourist Record

1. **Scan or provide QR code image**:
   ```bash
   python verify_qr.py path/to/qr_code.png
   ```

2. **Verification process**:
   - Decode QR code data
   - Connect to blockchain
   - Retrieve stored record
   - Verify cryptographic signatures
   - Validate message hashes

## 📊 Sample Tourist Data

```json
{
  "name": "Khush Katariya",
  "passport_no": "X1234567",
  "itinerary": ["Aizawl", "Champhai", "Reiek"],
  "emergency_contact": "+91-9876543210"
}
```

## 🔐 Security Features

### Quantum-Resistant Cryptography
- **Algorithm**: ML-DSA-44 (NIST-standardized Dilithium)
- **Key Sizes**: 
  - Public Key: 1312 bytes
  - Secret Key: 2560 bytes
  - Signature: ~2420 bytes

### Blockchain Security
- **Immutable Records**: Data stored on Ethereum blockchain
- **Smart Contract Verification**: Solidity-based validation
- **Transaction Hashing**: Keccak-256 message hashing

### QR Code Security
- **Cryptographic Linking**: QR contains blockchain references
- **Data Integrity**: Hash verification prevents tampering
- **Minimal Data Exposure**: Only essential data in QR code

## 🛠️ Development

### Smart Contract Development

The `TouristSafety.sol` contract provides:
- `logTouristID()`: Store tourist records
- `getRecord()`: Retrieve specific records
- `getRecordCount()`: Get total record count

### Testing

```bash
# Test blockchain connection
python -c "from web3 import Web3; w3 = Web3(Web3.HTTPProvider('http://127.0.0.1:7545')); print('Connected:', w3.is_connected())"

# Test ML-DSA signatures
python -c "from pqcrypto.sign import ml_dsa_44; print('ML-DSA available:', ml_dsa_44)"

# Test QR code generation
python -c "import qrcode; qr = qrcode.make('test'); print('QR generation works')"
```

## 🚨 Troubleshooting

### Common Issues

1. **Module Import Errors**:
   ```bash
   pip install --upgrade pqcrypto web3 py-solc-x
   ```

2. **Blockchain Connection Failed**:
   - Ensure Ganache is running on port 7545
   - Check firewall settings
   - Verify network configuration

3. **QR Code Decoding Issues**:
   ```bash
   pip install pyzbar opencv-python
   # On Ubuntu/Debian:
   sudo apt-get install libzbar0
   ```

4. **Solidity Compilation Errors**:
   ```bash
   # Install Solidity compiler
   python -c "from solcx import install_solc; install_solc('0.8.0')"
   ```

## 🌐 Network Configuration

### Ganache Settings
```bash
ganache-cli \
  --deterministic \
  --accounts 10 \
  --host 0.0.0.0 \
  --port 7545 \
  --gasLimit 10000000
```

### Testnet Configuration
For deployment to Ethereum testnets (Sepolia, Goerli):
1. Get testnet ETH from faucets
2. Update RPC URLs in code
3. Configure private keys securely

## 📈 Performance Metrics

- **Key Generation**: ~50ms
- **Signature Creation**: ~100ms
- **Signature Verification**: ~50ms
- **Blockchain Transaction**: ~2-15 seconds
- **QR Code Generation**: ~100ms

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 👥 Authors

- **Khush Katariya** - *Initial work* - [GitHub Profile](https://github.com/yourusername)

## 🙏 Acknowledgments

- **NIST** for ML-DSA standardization
- **Ethereum Foundation** for blockchain infrastructure
- **PQCrypto** library maintainers
- **Web3.py** development team

## 📚 References

- [NIST Post-Quantum Cryptography](https://csrc.nist.gov/projects/post-quantum-cryptography)
- [ML-DSA Specification](https://nvlpubs.nist.gov/nistpubs/FIPS/NIST.FIPS.204.ipd.pdf)
- [Ethereum Documentation](https://ethereum.org/en/developers/docs/)
- [Solidity Documentation](https://docs.soliditylang.org/)

---

⚡ **Built with quantum-resistant security for the future of digital identity verification** ⚡
