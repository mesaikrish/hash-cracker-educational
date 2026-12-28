"""Hash Cracker (Educational) - dictionary + brute-force, own hashes only.

Demonstrates why passwords need slow salted KDFs (Argon2id/bcrypt/scrypt).
Author: mesaikrish (BTech CSE, Cyber Security).
"""
import argparse, hashlib, itertools, string, time

ALGOS = {32: "md5", 40: "sha1", 64: "sha256", 128: "sha512"}
COMMON = ["password", "123456", "qwerty", "letmein", "admin", "welcome",
          "password123", "iloveyou", "monkey", "dragon", "football", "sunshine"]

def detect(target):
    algo = ALGOS.get(len(target.strip()))
    if not algo: raise ValueError("Unknown hash length; expected MD5/SHA-1/SHA-256/SHA-512 hex.")
    return algo

def digest(algo, text, salt=""):
    return hashlib.new(algo, (salt + text).encode()).hexdigest()

def mutations(word):
    yield word
    yield word.capitalize()
    yield word.upper()
    for suffix in ("1", "12", "123", "1234", "!", "2024", "2025", "2026"):
        yield word + suffix
        yield word.capitalize() + suffix

def dictionary_attack(target, algo, words, salt=""):
    attempts = 0
    for word in words:
        for candidate in mutations(word.strip()):
            attempts += 1
            if digest(algo, candidate, salt) == target: return candidate, attempts
    return None, attempts

def brute_force(target, algo, max_length, charset, salt=""):
    attempts = 0
    for length in range(1, max_length + 1):
        for combo in itertools.product(charset, repeat=length):
            candidate = "".join(combo); attempts += 1
            if digest(algo, candidate, salt) == target: return candidate, attempts
    return None, attempts

def report(found, attempts, start):
    elapsed = max(time.time() - start, 1e-9)
    rate = attempts / elapsed
    if found: print(f"[+] Cracked in {elapsed:.2f}s after {attempts:,} attempts ({rate:,.0f}/s): {found}")
    else: print(f"[-] Not cracked after {attempts:,} attempts in {elapsed:.2f}s ({rate:,.0f}/s). Try a bigger wordlist.")

def main():
    p = argparse.ArgumentParser(description="Educational hash cracker (own hashes only).")
    p.add_argument("hash", nargs="?", help="hex hash to crack")
    p.add_argument("--wordlist", help="wordlist file for dictionary attack")
    p.add_argument("--bruteforce", action="store_true")
    p.add_argument("--max-length", type=int, default=4)
    p.add_argument("--charset", default=string.ascii_lowercase + string.digits)
    p.add_argument("--make-hash", metavar="TEXT", help="print MD5/SHA-256 of TEXT and exit")
    p.add_argument("--demo", action="store_true")
    a = p.parse_args()
    print("Ethical use only: crack hashes you created or may test in a lab/CTF.\n")
    if a.make_hash:
        print("MD5:   ", digest("md5", a.make_hash))
        print("SHA256:", digest("sha256", a.make_hash)); return
    if a.demo:
        target = digest("md5", "password123")
        print(f"Demo target MD5(password123) = {target}")
        start = time.time(); found, n = dictionary_attack(target, "md5", COMMON); report(found, n, start)
        salted = digest("md5", "password123", salt="s3cret-salt")
        print(f"\nSame password with a salt: {salted}")
        start = time.time(); found, n = dictionary_attack(salted, "md5", COMMON); report(found, n, start)
        print("Lesson: salts + slow KDFs (Argon2id/bcrypt) defeat this attack."); return
    if not a.hash: p.print_help(); return
    target = a.hash.strip().lower(); algo = detect(target)
    print(f"Hash type: {algo.upper()}")
    start = time.time()
    if a.bruteforce:
        found, n = brute_force(target, algo, a.max_length, a.charset)
    else:
        words = open(a.wordlist, encoding="utf-8", errors="ignore") if a.wordlist else COMMON
        found, n = dictionary_attack(target, algo, words)
    report(found, n, start)

if __name__ == "__main__":
    main()
