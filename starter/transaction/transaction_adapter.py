# transaction_adapter.py

from transaction.transaction import Transaction
from transaction.transaction_category import TransactionCategory


class TransactionAdapter:
    """Adapter to convert external transaction formats to internal Transaction."""

    def __init__(self, external_transaction):
        self.external_transaction = external_transaction

    def to_transaction(self):
        """Convert an external transaction to a standard Transaction.

        Returns:
            Transaction: A Transaction object with the external amount and INCOME category.
        """
        return Transaction(
            self.external_transaction.amount,
            TransactionCategory.INCOME
        )
