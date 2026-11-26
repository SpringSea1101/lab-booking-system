import bcrypt


def hash_password(password: str) -> str:
    """对密码进行加密"""
    # 把密码处理成用于存储的哈希字符串
    return bcrypt.hashpw(password.encode("utf-8"), bcrypt.gensalt()).decode("utf-8")


def verify_password(password: str, hashed_password: str) -> bool:
    """验证密码的有效性"""
    # 判断输入密码是否与已存储的哈希匹配
    # 哈希不用于还原原始密码
    return bcrypt.checkpw(password.encode("utf-8"), hashed_password.encode("utf-8"))
