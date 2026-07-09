from pwdlib import PasswordHash

password_hash = PasswordHash.recommended()


def hashPassword(plain_password: str) -> str:
    """แปลง plain text password เป็น hash"""
    return password_hash.hash(plain_password)


def verifyPassword(plain_password: str, hashed_password: str) -> bool:
    """ตรวจสอบว่า plain password ตรงกับ hash หรือไม่"""
    return password_hash.verify(plain_password, hashed_password)