import hashlib
import time
import json
from dataclasses import dataclass, asdict
from typing import List, Optional

def sha256(s: str) -> str:
    return hashlib.sha256(s.encode()).hexdigest()

@dataclass
class Certificate:
    cert_id: str        # unique id (could be roll no, uuid, etc.)
    student_name: str
    degree: str
    issuer: str         # university/institute
    issue_date: str     # ISO date string: YYYY-MM-DD

    def to_string(self) -> str:
        # Deterministic serialization for hashing
        return f"{self.cert_id}|{self.student_name}|{self.degree}|{self.issuer}|{self.issue_date}"

@dataclass
class Block:
    index: int
    previous_hash: str
    certificate: Certificate
    timestamp: float = None
    nonce: int = 0
    hash: str = None

    def __post_init__(self):
        if self.timestamp is None:
            self.timestamp = time.time()
        self.hash = self.calculate_hash()

    def calculate_hash(self) -> str:
        block_string = f"{self.index}{self.timestamp}{self.previous_hash}{self.certificate.to_string()}{self.nonce}"
        return sha256(block_string)

class Blockchain:
    def __init__(self):
        self.chain: List[Block] = [self._create_genesis_block()]

    def _create_genesis_block(self) -> Block:
        genesis_cert = Certificate(
            cert_id="0", student_name="GENESIS", degree="GENESIS", issuer="GENESIS", issue_date="1970-01-01"
        )
        return Block(index=0, previous_hash="0", certificate=genesis_cert)

    def add_certificate(self, cert: Certificate) -> Block:
        prev = self.chain[-1]
        block = Block(index=len(self.chain), previous_hash=prev.hash, certificate=cert)
        self.chain.append(block)
        return block

    def is_chain_valid(self) -> bool:
        for i in range(1, len(self.chain)):
            curr, prev = self.chain[i], self.chain[i-1]
            if curr.hash != curr.calculate_hash():
                return False
            if curr.previous_hash != prev.hash:
                return False
        return True

    def find_by_cert_id(self, cert_id: str) -> Optional[Block]:
        for b in self.chain:
            if b.certificate.cert_id == cert_id:
                return b
        return None

    def to_dict(self):
        out = []
        for b in self.chain:
            out.append({
                "index": b.index,
                "previous_hash": b.previous_hash,
                "hash": b.hash,
                "timestamp": b.timestamp,
                "certificate": asdict(b.certificate),
            })
        return out

    def export_json(self, path: str = "chain.json") -> None:
        with open(path, "w", encoding="utf-8") as f:
            json.dump(self.to_dict(), f, indent=2)

def demo():
    # Simple demo usage
    bc = Blockchain()
    bc.add_certificate(Certificate("CERT-001", "Alice Sharma", "B.Tech CSE", "ABC University", "2023-06-15"))
    bc.add_certificate(Certificate("CERT-002", "Rohit Singh", "MBA", "XYZ Institute", "2024-05-10"))
    bc.add_certificate(Certificate("CERT-003", "Ishita Rao", "M.Sc Data Science", "Data Univ", "2025-07-20"))

    print("Chain valid:", bc.is_chain_valid())
    # Verify one certificate
    to_check = "CERT-002"
    blk = bc.find_by_cert_id(to_check)
    if blk:
        print(f"Certificate {to_check} found in block #{blk.index} with hash {blk.hash[:16]}...")
    else:
        print(f"Certificate {to_check} NOT found")

    bc.export_json("chain.json")
    print("Exported chain.json")

if __name__ == "__main__":
    demo()
