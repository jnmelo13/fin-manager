# balance_observer.py

from transaction.transaction_category import TransactionCategory


class IBalanceObserver:
    """Abstract base class for balance observers."""

    def update(self, balance, transaction):
        """Handle balance updates.

        Args:
            balance: The Balance instance that changed.
            transaction: The transaction that caused the change.
        """
        raise NotImplementedError("Subclasses must implement update method.")


class PrintObserver(IBalanceObserver):
    """Observer that prints balance changes to console."""

    def update(self, balance, transaction):
        """Print balance update message.

        Args:
            balance: The Balance instance that changed.
            transaction: The transaction that caused the change.
        """
        action = "Income" if transaction.category == TransactionCategory.INCOME else "Expense"
        print(f"[PrintObserver] {action} of ${transaction.amount} applied. "
              f"New balance: ${balance.get_balance():.2f}")


class LowBalanceAlertObserver(IBalanceObserver):
    """Observer that alerts when balance falls below a threshold.

    The alert triggers only on transition from above to below threshold.
    It resets when balance recovers above threshold.
    """

    def __init__(self, threshold):
        """Initialize the observer with a threshold.

        Args:
            threshold: The balance threshold below which to trigger alerts.
        """
        self.threshold = threshold
        self.alert_triggered = False
        self._was_above_threshold = True

    def update(self, balance, transaction):
        """Alert if balance drops below threshold (on transition).

        Args:
            balance: The Balance instance that changed.
            transaction: The transaction that caused the change.
        """
        current_balance = balance.get_balance()
        is_below_threshold = current_balance < self.threshold

        if is_below_threshold and self._was_above_threshold:
            self.alert_triggered = True
            print(f"[ALERT] Balance ${current_balance:.2f} is below threshold ${self.threshold}!")
        elif not is_below_threshold:
            self.alert_triggered = False
            self._was_above_threshold = True

        if is_below_threshold:
            self._was_above_threshold = False
