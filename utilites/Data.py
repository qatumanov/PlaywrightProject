from dataclasses import dataclass


@dataclass(frozen=True)
class TestData:
    standard_cred = "standard_user"
    password_cred = "secret_sauce"
    first_name = "Sergey"
    last_name = "Tumanov"
    post_code = "123456"
