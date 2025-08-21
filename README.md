# 🎓 Blockchain-based Certificate Verification (Python)

A minimal blockchain project that stores certificate records on-chain to prevent forgery.
Clean, short, and ready to upload to GitHub or demo in competitions.

## ✨ Features
- Each certificate becomes a block linked by SHA-256 hashes
- Full chain integrity validation
- Look up certificates by `cert_id`
- Exports the whole chain to `chain.json` for transparency

## 🛠️ Tech
- Python 3.8+
- Standard library only (no external dependencies)

## 🚀 Quick Start (Demo)
```bash
python certificate_chain.py
# Shows validity, demonstrates a lookup, and writes chain.json
```

## 🧰 Simple CLI (optional)
```bash
# Add a certificate
python cli.py add CERT-1001 "Ishwari Nalawade" "B.Tech CSE" "ABC University" 2025-06-15

# List all certificates
python cli.py list

# Verify a certificate by ID
python cli.py verify CERT-1001
```

> Note: For simplicity the CLI creates a fresh in-memory chain each run.
> To persist across runs, load the previous `chain.json` and rebuild the chain (kept minimal for clarity).

## 📁 Project Structure
```
blockchain-certificate-verification/
├── certificate_chain.py  # core blockchain + demo
├── cli.py                # tiny command-line helper
├── README.md
├── LICENSE
└── .gitignore
```

## 🧪 How It Works
- A **Certificate** contains: `cert_id`, `student_name`, `degree`, `issuer`, `issue_date`.
- A **Block** wraps a certificate and includes: `index`, `timestamp`, `previous_hash`, `hash`.
- The **Blockchain** is an array of blocks. Each block's `previous_hash` links to the prior block.
- Changing any certificate alters the block hash and breaks validation → **immutability**.

## 📦 Push to GitHub
```bash
git init
git add .
git commit -m "Add blockchain-based certificate verification (Python)"
git branch -M main
git remote add origin https://github.com/<your-username>/blockchain-certificate-verification.git
git push -u origin main
```

## ⚠️ Notes
- This is a **demo/learning** project. Real systems require wallets, decentralized storage, access control, etc.

## 📄 License
MIT
