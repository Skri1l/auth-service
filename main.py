import logging
import strawberry
from fastapi import FastAPI
from strawberry.fastapi import GraphQLRouter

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


@strawberry.type
class Query:
    @strawberry.field
    def login(self, username: str, password: str) -> str:
        return login(username, password)


schema = strawberry.Schema(query=Query)

app = FastAPI()

graphql_app = GraphQLRouter(schema)

app.include_router(graphql_app, prefix="/graphql")