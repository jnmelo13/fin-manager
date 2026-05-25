import unittest
from transaction.transaction_factory import TransactionFactory
from transaction.transaction import Transaction
from transaction.transaction_category import TransactionCategory
from transaction.external_income_transaction import ExternalFreelanceIncome


class TestTransactionFactory(unittest.TestCase):

    def test_create_income(self):
        txn = TransactionFactory.create_income(100)
        self.assertEqual(txn.amount, 100)
        self.assertEqual(txn.category, TransactionCategory.INCOME)

    def test_create_expense(self):
        txn = TransactionFactory.create_expense(50)
        self.assertEqual(txn.amount, 50)
        self.assertEqual(txn.category, TransactionCategory.EXPENSE)

    def test_create_income_invalid_amount(self):
        with self.assertRaises(ValueError):
            TransactionFactory.create_income(0)
        with self.assertRaises(ValueError):
            TransactionFactory.create_income(-10)

    def test_create_expense_invalid_amount(self):
        with self.assertRaises(ValueError):
            TransactionFactory.create_expense(0)
        with self.assertRaises(ValueError):
            TransactionFactory.create_expense(-20)

    def test_from_external(self):
        ext_txn = ExternalFreelanceIncome(500, "INV-12345", "Website development")
        txn = TransactionFactory.from_external(ext_txn)
        self.assertEqual(txn, Transaction(500, TransactionCategory.INCOME))


if __name__ == "__main__":
    unittest.main()
