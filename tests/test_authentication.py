from http import HTTPStatus

from clients.authentication.authentication_client import get_authentication_client
from clients.authentication.authentication_shcema import LoginResponseSchema, LoginRequestSchema
from clients.users.public_users_client import get_public_users_client
from clients.users.users_schema import CreateUserRequestSchema
from tools.assertions.authentication import assert_login_response
from tools.assertions.base import assert_status_code
from tools.fakers import get_random_email


def test_login():
    public_users_client = get_public_users_client()
    authentication_client = get_authentication_client()
    create_user_request = CreateUserRequestSchema(
        email=get_random_email(),
        password="string",
        last_name="string",
        first_name="string",
        middle_name="string"
    )
    public_users_client.create_user(create_user_request)
    authentication_user = LoginRequestSchema(
        email=create_user_request.email,
        password=create_user_request.password
    )
    login_response = authentication_client.login_api(authentication_user)

    login_response_data = LoginResponseSchema.model_validate_json(login_response.text)
    assert_status_code(login_response.status_code, HTTPStatus.OK)
    assert_login_response(login_response_data)