"""self is the conventional name for the first parameter of an instance method.

When you call auth_service.login(), Python passes auth_service as self.
The method sets self.is_authed to True, and logout() sets it back to False.
Both changes apply only to auth_service. Auth.is_authed stays False.
"""


class Auth:
    """Track the login state of a single instance."""

    is_authed = False

    def login(self):
        """Mark this instance as logged in."""
        self.is_authed = True

    def logout(self):
        """Mark this instance as logged out."""
        self.is_authed = False


auth_service = Auth()
auth_service.login()
# Auth.is_authed(auth_service)
print(auth_service.is_authed)
auth_service.logout()
print(auth_service.is_authed)
