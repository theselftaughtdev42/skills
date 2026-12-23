class PaymentGateway:
    """Thin wrapper over the card processor."""

    def charge(self, customer_id: int, amount_pence: int) -> str:
        raise NotImplementedError

    def refund(self, payment_id: str, amount_pence: int) -> None:
        raise NotImplementedError
