// SPDX-License-Identifier: MIT
pragma solidity ^0.8.0;

contract TouristSafety {
    struct TouristRecord {
        bytes32 messageHash;
        bytes signature;  // Change from string to bytes
        uint256 timestamp;
        address submitter;
    }
    
    TouristRecord[] public touristRecords;
    
    event TouristIDLogged(uint256 indexed recordId, bytes32 messageHash, address submitter);
    
    function logTouristID(bytes32 _messageHash, bytes calldata _signature) public {
        uint256 recordId = touristRecords.length;
        touristRecords.push(TouristRecord({
            messageHash: _messageHash,
            signature: _signature,  // Store as bytes instead of string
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
        bytes memory signature,  // Return as bytes
        uint256 timestamp,
        address submitter
    ) {
        require(_index < touristRecords.length, "Record does not exist");
        TouristRecord memory record = touristRecords[_index];
        return (record.messageHash, record.signature, record.timestamp, record.submitter);
    }
}