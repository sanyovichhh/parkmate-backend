from rest_framework.authentication import SessionAuthentication


class CSRFSessionAuthentication(SessionAuthentication):
    def authenticate(self, request):
        session = super().authenticate(request)
        if session is None:
            # Login and registration also accept requests without an existing session.
            self.enforce_csrf(request)
        return session
