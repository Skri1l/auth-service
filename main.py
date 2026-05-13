import logging

logging.basicConfig(level=logging.INFO)

logger = logging.getLogger(__name__)

users = {
    "admin": "1234",
    "ivan": "qwerty"
}


def login(username, password):
    logger.info(f"Login attempt for user: {username}")

    if username not in users:
        logger.warning("User does not exist")
        return "user not found"

    if users[username] != password:
        logger.warning("Wrong password")
        return "wrong password"

    logger.info("Login successful")
    return "success"