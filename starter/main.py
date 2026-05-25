"""Personal Finance Manager - Entry Point.

This module demonstrates the use of Singleton, Observer, Adapter, and Factory
design patterns in a personal finance management application.
"""
from balance.balance import Balance
from balance.balance_observer import LowBalanceAlertObserver, PrintObserver
from transaction.transaction import Transaction
from transaction.transaction_category import TransactionCategory
from transaction.transaction_adapter import TransactionAdapter
from transaction.external_income_transaction import ExternalFreelanceIncome
from transaction.transaction_factory import TransactionFactory


def main():
    """Run the personal finance manager demonstration."""
    print("=" * 60)
    print("Personal Finance Manager")
    print("=" * 60)

    # Get Balance singleton instance and reset for clean state
    balance = Balance.get_instance()
    balance.reset()

    # Register observers (Observer pattern)
    print("\nRegistering observers...")
    print_observer = PrintObserver()
    low_balance_observer = LowBalanceAlertObserver(threshold=100)
    balance.register_observer(print_observer)
    balance.register_observer(low_balance_observer)
    print("- PrintObserver registered")
    print("- LowBalanceAlertObserver registered (threshold: $100)")

    # Create standard transactions
    print("\n" + "-" * 60)
    print("Creating transactions...")
    print("-" * 60)

    transactions = [
        Transaction(100, TransactionCategory.INCOME),
        Transaction(50, TransactionCategory.EXPENSE),
        Transaction(200, TransactionCategory.INCOME),
        Transaction(75, TransactionCategory.EXPENSE),
    ]

    # Create an external income transaction (via Adapter pattern)
    print("\nAdapting external freelance income (Adapter pattern)...")
    freelance_income = ExternalFreelanceIncome(1200, "INV-98765", "Mobile App Project")
    adapter = TransactionAdapter(freelance_income)
    adapted_transaction = adapter.to_transaction()
    print(f"- Adapted: Invoice {freelance_income.invoice_id} - {freelance_income.description}")

    all_transactions = transactions + [adapted_transaction]

    # Apply all transactions to balance
    print("\n" + "-" * 60)
    print("Applying transactions...")
    print("-" * 60 + "\n")

    for txn in all_transactions:
        balance.apply_transaction(txn)

    # Print final summary
    print("\n" + "=" * 60)
    print("FINAL SUMMARY")
    print("=" * 60)
    print(balance.summary())
    print(f"Total transactions processed: {len(all_transactions)}")

    # Demonstrate Factory pattern
    print("\n" + "-" * 60)
    print("Factory Pattern Demo")
    print("-" * 60)
    factory_income = TransactionFactory.create_income(50)
    balance.apply_transaction(factory_income)
    print(f"\n{balance.summary()}")


if __name__ == "__main__":
    main()
