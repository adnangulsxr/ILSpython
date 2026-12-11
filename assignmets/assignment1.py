"""SecureBank: a CLI bank with hashed logins and a tamper-evident ledger.
Run in the VS Code terminal:  python securebank.py   (no installs needed)
"""
import getpass
import hashlib
import hmac
import os
import re
import sqlite3
import time
from datetime import date, datetime
from decimal import Decimal, InvalidOperation
from pathlib import Path

HERE = Path(__file__).parent
DB_FILE = HERE / "securebank.db"
KEY_FILE = HERE / "ledger.key"

MAX_TRIES = 3             # wrong password/MPIN attempts before a lock
LOCK_SECONDS = 60
IDLE_LIMIT = 120          # auto sign-out after this many idle seconds
DAILY_LIMIT = 25_000_00   # in paise (Rs 25,000)

CYAN, GREEN, RED, END = "\033[96m", "\033[92m", "\033[91m", "\033[0m"


class BankError(Exception):
    """A broken rule. The message is shown to the user."""


# ---------- security ----------
def hash_secret(secret, salt=None):
    """Salted, slow hash so real passwords/MPINs are never stored."""
    salt = salt or os.urandom(16)
    digest = hashlib.pbkdf2_hmac("sha256", secret.encode(), salt, 200_000)
    return f"{salt.hex()}:{digest.hex()}"


def matches(secret, stored):
    salt = bytes.fromhex(stored.split(":")[0])
    return hmac.compare_digest(hash_secret(secret, salt), stored)


def load_key():
    if not KEY_FILE.exists():
        KEY_FILE.write_bytes(os.urandom(32))
    return KEY_FILE.read_bytes()


KEY = load_key()


def sign(*parts):
    """Fingerprint of some data that only someone with the key can create."""
    message = "|".join(map(str, parts)).encode()
    return hmac.new(KEY, message, hashlib.sha256).hexdigest()


# ---------- money (stored as whole paise, so no float errors) ----------
def to_paise(text):
    try:
        value = Decimal(text.replace(",", "").strip())
    except InvalidOperation:
        raise BankError("That is not a number.")
    if not value.is_finite() or not 0 < value <= 100_000:
        raise BankError("Enter an amount above 0, up to 1,00,000.")
    if value * 100 % 1:
        raise BankError("Only 2 decimal places are allowed.")
    return int(value * 100)


def rupees(paise):
    return f"{'-' if paise < 0 else ''}₹{abs(paise) // 100:,}.{abs(paise) % 100:02d}"


# ---------- banking logic ----------
class Bank:
    def __init__(self):
        self.db = sqlite3.connect(DB_FILE)
        self.db.row_factory = sqlite3.Row
        self.db.executescript("""
            CREATE TABLE IF NOT EXISTS users(
                id INTEGER PRIMARY KEY, name TEXT, email TEXT UNIQUE,
                password TEXT, mpin TEXT, balance INTEGER DEFAULT 0,
                fails INTEGER DEFAULT 0, locked_until REAL DEFAULT 0, seal TEXT);
            CREATE TABLE IF NOT EXISTS ledger(
                id INTEGER PRIMARY KEY, user_id INTEGER, kind TEXT,
                amount INTEGER, balance INTEGER, time TEXT, hash TEXT);
        """)

    def user(self, uid):
        return self.db.execute("SELECT * FROM users WHERE id=?", (uid,)).fetchone()

    def find(self, email):
        query = "SELECT * FROM users WHERE email=?"
        return self.db.execute(query, (email.strip().lower(),)).fetchone()

    def history(self, uid):
        query = "SELECT * FROM ledger WHERE user_id=? ORDER BY id"
        return self.db.execute(query, (uid,)).fetchall()

    def register(self, name, email, password):
        name, email = name.strip(), email.strip().lower()
        if not name:
            raise BankError("Name cannot be empty.")
        if not re.fullmatch(r"[^@\s]+@[^@\s]+\.[^@\s]+", email):
            raise BankError("Invalid email address.")
        if len(password) < 8 or not re.search(r"[A-Za-z]", password) or not re.search(r"\d", password):
            raise BankError("Password needs 8+ characters with letters and numbers.")
        if self.find(email):
            raise BankError("That email is already registered.")
        with self.db:
            uid = self.db.execute(
                "INSERT INTO users(name,email,password) VALUES(?,?,?)",
                (name, email, hash_secret(password))).lastrowid
            self.db.execute("UPDATE users SET seal=? WHERE id=?", (sign(uid, 0, "START"), uid))

    def check(self, uid, secret, column):
        """Verify password or MPIN and lock the account after repeated failures."""
        user = self.user(uid)
        wait = int(user["locked_until"] - time.time())
        if wait > 0:
            raise BankError(f"Account locked. Try again in {wait}s.")
        ok = matches(secret, user[column])
        fails, until = (0 if ok else user["fails"] + 1), 0
        if fails >= MAX_TRIES:
            fails, until = 0, time.time() + LOCK_SECONDS
        with self.db:
            self.db.execute("UPDATE users SET fails=?, locked_until=? WHERE id=?",
                            (fails, until, uid))
        if until:
            raise BankError(f"Too many wrong attempts. Locked for {LOCK_SECONDS}s.")
        if not ok:
            what = "MPIN" if column == "mpin" else "email or password"
            raise BankError(f"Wrong {what}. {MAX_TRIES - fails} tries left.")

    def sign_in(self, email, password):
        user = self.find(email)
        if not user:
            raise BankError("Wrong email or password.")
        self.check(user["id"], password, "password")
        return user["id"]

    def set_mpin(self, uid, password, pin, again):
        self.check(uid, password, "password")
        if not re.fullmatch(r"\d{4}|\d{6}", pin) or len(set(pin)) == 1:
            raise BankError("Use 4 or 6 digits, not all the same.")
        if pin != again:
            raise BankError("MPINs do not match.")
        with self.db:
            self.db.execute("UPDATE users SET mpin=? WHERE id=?", (hash_secret(pin), uid))

    def audit(self, uid):
        """Replay the hash chain. Returns None if nothing was tampered with."""
        last = "START"
        for t in self.history(uid):
            expected = sign(uid, t["kind"], t["amount"], t["balance"], t["time"], last)
            if t["hash"] != expected:
                return f"transaction #{t['id']} was altered, or one before it removed"
            last = t["hash"]
        user = self.user(uid)
        if user["seal"] != sign(uid, user["balance"], last):
            return "balance or history was edited outside the app"
        return None

    def record(self, uid, amount, kind):
        """Add one ledger entry. Must be called inside `with self.db`."""
        if self.audit(uid):
            raise BankError("Blocked: an account involved is frozen for tampering.")
        balance = self.user(uid)["balance"] + amount
        if balance < 0:
            raise BankError("Insufficient balance.")
        history = self.history(uid)
        last = history[-1]["hash"] if history else "START"
        now = datetime.now().isoformat(" ", "seconds")
        entry = sign(uid, kind, amount, balance, now, last)
        self.db.execute(
            "INSERT INTO ledger(user_id,kind,amount,balance,time,hash) VALUES(?,?,?,?,?,?)",
            (uid, kind, amount, balance, now, entry))
        self.db.execute("UPDATE users SET balance=?, seal=? WHERE id=?",
                        (balance, sign(uid, balance, entry), uid))

    def check_limit(self, uid, amount):
        query = ("SELECT COALESCE(SUM(amount),0) FROM ledger "
                 "WHERE user_id=? AND amount<0 AND time LIKE ?")
        spent = -self.db.execute(query, (uid, f"{date.today()}%")).fetchone()[0]
        if spent + amount > DAILY_LIMIT:
            raise BankError(f"Daily limit crossed. Left today: {rupees(DAILY_LIMIT - spent)}")

    def deposit(self, uid, amount):
        with self.db:
            self.record(uid, amount, "Deposit")

    def withdraw(self, uid, amount):
        self.check_limit(uid, amount)
        with self.db:
            self.record(uid, -amount, "Withdrawal")

    def transfer(self, uid, email, amount):
        other = self.find(email)
        if not other or other["id"] == uid:
            raise BankError("Enter another registered user's email.")
        self.check_limit(uid, amount)
        with self.db:  # both sides succeed, or neither does
            self.record(uid, -amount, f"To {other['email']}")
            self.record(other["id"], amount, f"From {self.user(uid)['email']}")


# ---------- command line UI ----------
def screen(title, *rows):
    os.system("cls" if os.name == "nt" else "clear")
    bar = "═" * 44
    print(f"{CYAN}╔{bar}╗\n║{title[:44]:^44}║\n╠{bar}╣")
    for row in rows:
        print(f"║   {row:<41}║")
    print(f"╚{bar}╝{END}")
    return input("Choose > ").strip()


def hidden(prompt):
    return getpass.getpass(f"{prompt} (typing is hidden): ")


def confirm_mpin(bank, uid):
    if not bank.user(uid)["mpin"]:
        raise BankError("Set your MPIN first (option 6).")
    bank.check(uid, hidden("MPIN"), "mpin")


def statement(bank, uid):
    history = bank.history(uid)
    if not history:
        print("No transactions yet.")
        return
    print(f"\n{'Date':<18}{'Details':<28}{'Amount':>14}{'Balance':>14}")
    for t in history[-8:]:
        colour = RED if t["amount"] < 0 else GREEN
        print(f"{t['time'][:16]:<18}{t['kind'][:27]:<28}"
              f"{colour}{rupees(t['amount']):>14}{END}{rupees(t['balance']):>14}")
    values = [t["balance"] for t in history[-30:]]
    low, span = min(values), (max(values) - min(values)) or 1
    print("\nBalance trend:", "".join("▁▂▃▄▅▆▇█"[(v - low) * 7 // span] for v in values))


def dashboard(bank, uid):
    while True:
        shown_at = time.time()
        choice = screen(f"Welcome, {bank.user(uid)['name']}",
                        "1  Check balance", "2  Deposit", "3  Withdraw",
                        "4  Send money", "5  Mini statement",
                        "6  Set / reset MPIN", "0  Sign out")
        if time.time() - shown_at > IDLE_LIMIT:
            input("Session expired. Press Enter to sign in again.")
            return
        if choice == "0":
            return
        try:
            if choice == "1":
                confirm_mpin(bank, uid)
                problem = bank.audit(uid)
                if problem:
                    print(f"{RED}TAMPERING DETECTED: {problem}.{END}")
                else:
                    print(f"{GREEN}Balance: {rupees(bank.user(uid)['balance'])} (ledger verified){END}")
            elif choice == "2":
                bank.deposit(uid, to_paise(input("Amount ₹ ")))
                print(f"{GREEN}Money deposited.{END}")
            elif choice == "3":
                amount = to_paise(input("Amount ₹ "))
                confirm_mpin(bank, uid)
                bank.withdraw(uid, amount)
                print(f"{GREEN}Please collect your cash.{END}")
            elif choice == "4":
                email = input("Receiver's email: ")
                amount = to_paise(input("Amount ₹ "))
                confirm_mpin(bank, uid)
                bank.transfer(uid, email, amount)
                print(f"{GREEN}Money sent.{END}")
            elif choice == "5":
                confirm_mpin(bank, uid)
                statement(bank, uid)
            elif choice == "6":
                bank.set_mpin(uid, hidden("Account password"),
                              hidden("New MPIN"), hidden("Repeat MPIN"))
                print(f"{GREEN}MPIN saved.{END}")
            else:
                print("Pick a number from the menu.")
        except BankError as error:
            print(f"{RED}{error}{END}")
        input("\nPress Enter to continue...")


def main():
    bank = Bank()
    while True:
        choice = screen("SECUREBANK", "1  Sign in", "2  Create account", "0  Exit")
        try:
            if choice == "1":
                uid = bank.sign_in(input("Email: "), hidden("Password"))
                dashboard(bank, uid)
                continue
            if choice == "2":
                name, email = input("Full name: "), input("Email: ")
                password = hidden("Password (8+, letters and numbers)")
                if password != hidden("Repeat password"):
                    raise BankError("Passwords do not match.")
                bank.register(name, email, password)
                print(f"{GREEN}Account created. Now sign in.{END}")
            elif choice == "0":
                break
        except BankError as error:
            print(f"{RED}{error}{END}")
        input("\nPress Enter to continue...")


if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        print("\nGoodbye!")
