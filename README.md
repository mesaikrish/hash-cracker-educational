# 🔓 Hash Cracker (Educational)

An educational Python tool that recovers plaintext from MD5/SHA-1/SHA-256 hashes using **dictionary** and **brute-force** attacks — built to demonstrate, hands-on, why fast unsalted hashes must never store passwords.

> BTech CSE (Cyber Security) portfolio project by [@mesaikrish](https://github.com/mesaikrish).
> ⚠️ **Ethical use only.** Crack only hashes you created yourself or are explicitly authorised to test in a lab/CTF. Never attack other people's credentials or leaked databases.

## Features
- Auto-detects hash type by length (MD5 32, SHA-1 40, SHA-256 64 hex chars)
- **Dictionary attack** with a wordlist file, plus common-password mutations (capitalise, append digits/`!`)
- **Brute-force attack** over a configurable charset and max length
- Reports attempts, elapsed time, and guesses/second
- `--make-hash` helper to create your own test hashes
- Salt demonstration: shows how a salt defeats the same dictionary attack
- Zero dependencies — Python standard library only

## Tech Stack
Python 3.8+ · `hashlib`, `itertools`, `argparse`, `time`

## Usage
```bash
git clone https://github.com/mesaikrish/hash-cracker-educational.git
cd hash-cracker-educational
python hash_cracker_educational.py --make-hash password123
python hash_cracker_educational.py 482c811da5d5b4bc6d497ffa98491e38 --wordlist rockyou.txt
python hash_cracker_educational.py <sha256> --bruteforce --max-length 4
python hash_cracker_educational.py --demo
```

Example output:
```text
Hash type: MD5
[+] Cracked in 0.03s after 1,204 attempts: password123
```

## The Lesson (Interview Talking Point)
MD5/SHA are **fast by design** — a GPU tries billions per second, so weak passwords fall instantly. Password storage needs a **slow, salted, memory-hard KDF**: Argon2id, bcrypt, or scrypt. Salts defeat rainbow tables and precomputation; slowness makes each guess expensive. This project proves the attack so you can defend against it.

## Future Improvements
- Rule-based mangling, GPU/multiprocessing speed-up, hashcat mode export
- Benchmark table: MD5 vs bcrypt vs Argon2id guesses/second

## Author
**mesaikrish** — BTech CSE, Cyber Security. Open to internships and collaboration.

## Licence
MIT — free to use for learning and authorised lab work only.
