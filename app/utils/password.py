import bcrypt


def hash_password(password: str) -> str:
    """
    对密码进行哈希处理
    """
    salt = bcrypt.gensalt()
    hashed_password = bcrypt.hashpw(password.encode("utf-8"), salt)
    return hashed_password.decode("utf-8")
