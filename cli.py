import argparse
from certificate_chain import Blockchain, Certificate

def main():
    parser = argparse.ArgumentParser(description="Blockchain-based Certificate Verification (demo)")
    sub = parser.add_subparsers(dest="cmd", required=True)

    addp = sub.add_parser("add", help="Add a certificate block")
    addp.add_argument("cert_id")
    addp.add_argument("student_name")
    addp.add_argument("degree")
    addp.add_argument("issuer")
    addp.add_argument("issue_date", help="YYYY-MM-DD")

    listp = sub.add_parser("list", help="List all certificates")

    ver = sub.add_parser("verify", help="Verify certificate by ID")
    ver.add_argument("cert_id")

    args = parser.parse_args()

    # Fresh chain each run (for demo). Persistent storage would serialize and reload.
    bc = Blockchain()

    if args.cmd == "add":
        cert = Certificate(args.cert_id, args.student_name, args.degree, args.issuer, args.issue_date)
        blk = bc.add_certificate(cert)
        print(f"Added block #{blk.index} with hash {blk.hash}")
        bc.export_json("chain.json")
    elif args.cmd == "list":
        for b in bc.chain:
            c = b.certificate
            print(f"[{b.index}] {c.cert_id} | {c.student_name} | {c.degree} | {c.issuer} | {c.issue_date} | hash={b.hash[:16]}...")
    elif args.cmd == "verify":
        blk = bc.find_by_cert_id(args.cert_id)
        if blk and bc.is_chain_valid():
            print(f"VALID: Certificate {args.cert_id} exists in block #{blk.index}"
                  f" with hash {blk.hash}")
        else:
            print("INVALID or NOT FOUND: Certificate does not exist on chain or chain invalid")

if __name__ == "__main__":
    main()
