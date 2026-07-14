import logging
from typing import Protocol

from app.core.config import get_settings

logger = logging.getLogger("solisa.otp")


class OtpProvider(Protocol):
    async def send(self, phone: str, code: str) -> None: ...

    def fixed_code(self) -> str | None:
        """Retourne un code fixe à utiliser à la place d'un code aléatoire
        (uniquement pour les providers de test), ou None pour un provider réel."""
        ...


class MockOtpProvider:
    """Provider local uniquement (21-Installation.md §12) : n'envoie jamais de
    SMS réel et refuse de fonctionner en dehors de l'environnement local."""

    FIXED_CODE = "123456"

    async def send(self, phone: str, code: str) -> None:
        settings = get_settings()
        if settings.app_env != "local":
            raise RuntimeError("MockOtpProvider ne doit jamais être utilisé hors environnement local")
        logger.info("otp_mock_send phone=%s code=%s", phone, code)

    def fixed_code(self) -> str | None:
        return self.FIXED_CODE


def get_otp_provider() -> OtpProvider:
    settings = get_settings()
    if settings.otp_provider == "mock":
        return MockOtpProvider()
    raise NotImplementedError(
        f"Fournisseur OTP '{settings.otp_provider}' non implémenté. "
        "Brancher un vrai fournisseur SMS avant la mise en production."
    )
