# transaction_factory.py

from transaction.transaction import Transaction
from transaction.transaction_category import TransactionCategory
from transaction.transaction_adapter import TransactionAdapter


class TransactionFactory:
    """Factory for creating Transaction objects.

    The Factory pattern centralizes transaction creation logic, providing:
    - A single point for validation (positive amounts)
    - Easy extension for new transaction types
    - Cleaner client code
    - Better testability
    """

    @staticmethod
    def create_income(amount, description=None):
        """Create an income transaction.

        Args:
            amount: The income amount (must be positive).
            description: Optional description for the transaction.

        Returns:
            Transaction: A new income transaction.

        Raises:
            ValueError: If amount is not positive.
        """
        TransactionFactory._validate_amount(amount)
        return Transaction(amount, TransactionCategory.INCOME)

    @staticmethod
    def create_expense(amount, description=None):
        """Create an expense transaction.

        Args:
            amount: The expense amount (must be positive).
            description: Optional description for the transaction.

        Returns:
            Transaction: A new expense transaction.

        Raises:
            ValueError: If amount is not positive.
        """
        TransactionFactory._validate_amount(amount)
        return Transaction(amount, TransactionCategory.EXPENSE)

    @staticmethod
    def from_external(external_transaction):
        """Create a transaction from an external source using the adapter.

        Args:
            external_transaction: An external transaction object (e.g., ExternalFreelanceIncome).

        Returns:
            Transaction: A transaction adapted from the external format.
        """
        adapter = TransactionAdapter(external_transaction)
        return adapter.to_transaction()

    @staticmethod
    def _validate_amount(amount):
        """Validate that amount is positive.

        Args:
            amount: The amount to validate.

        Raises:
            ValueError: If amount is not positive.
        """
        if amount <= 0:
            raise ValueError(f"Transaction amount must be positive, got {amount}")
