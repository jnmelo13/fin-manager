# balance.py

from transaction.transaction_category import TransactionCategory


class Balance:
    """Singleton to track the balance.

    This class implements the Singleton pattern to ensure only one instance
    exists throughout the application for managing the global balance state.
    """

    _instance = None

    def __new__(cls):
        """Create a new instance only if one doesn't exist."""
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance._balance = 0.0
            cls._instance._observers = []
        return cls._instance

    @classmethod
    def get_instance(cls):
        """Get the singleton instance of Balance.

        Returns:
            Balance: The single Balance instance.
        """
        if cls._instance is None:
            cls._instance = cls()
        return cls._instance

    def reset(self):
        """Reset the net balance to zero."""
        self._balance = 0.0

    def add_income(self, amount):
        """Add income to the balance.

        Args:
            amount: The income amount to add.
        """
        self._balance += amount

    def add_expense(self, amount):
        """Subtract expense from the balance.

        Args:
            amount: The expense amount to subtract.
        """
        self._balance -= amount

    def apply_transaction(self, transaction):
        """Apply a Transaction object to update the balance.

        Args:
            transaction (Transaction): The transaction to apply.

        Raises:
            ValueError: If the transaction category is invalid.
        """
        if transaction.category == TransactionCategory.INCOME:
            self.add_income(transaction.amount)
        elif transaction.category == TransactionCategory.EXPENSE:
            self.add_expense(transaction.amount)
        else:
            raise ValueError(f"Invalid transaction category: {transaction.category}")

        self._notify_observers(transaction)

    def get_balance(self):
        """Get the current net balance.

        Returns:
            float: The current balance.
        """
        return self._balance

    def summary(self):
        """Return a summary string of the net balance.

        Returns:
            str: A formatted summary of the balance.
        """
        return f"Current Balance: ${self._balance:.2f}"

    def register_observer(self, observer):
        """Register an observer to be notified of balance changes.

        Args:
            observer: An object implementing the IBalanceObserver interface.
        """
        self._observers.append(observer)

    def _notify_observers(self, transaction):
        """Notify all registered observers of a balance change.

        Args:
            transaction: The transaction that caused the change.
        """
        for observer in self._observers:
            observer.update(self, transaction)
