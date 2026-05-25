# Design Patterns Reflection

## Overview

This project implements a personal finance manager application that demonstrates four foundational object oriented design patterns. The goal was to create a clean, maintainable codebase that showcases how these patterns solve real world software design problems.

## Patterns Used

### 1. Singleton Pattern (Balance Class)

The Singleton pattern ensures that only one instance of the Balance class exists throughout the application. I chose this pattern because in a financial application, having multiple balance instances would lead to inconsistent state and potential data corruption. Imagine if different parts of the application were tracking different balances; it would be impossible to know the actual financial state.

The implementation uses Python's `__new__` method combined with a class level `_instance` variable. When anyone calls `Balance.get_instance()`, they always receive the same object. This guarantees that all transactions affect the same balance, and all observers watch the same state.

One trade off I encountered is that Singletons can make unit testing more difficult since the state persists between tests. I addressed this by adding a `reset()` method that clears the balance back to zero, which the test setup calls before each test.

### 2. Observer Pattern (PrintObserver and LowBalanceAlertObserver)

The Observer pattern allows objects to subscribe to changes in another object and receive notifications automatically. I implemented this for the balance notification system because it perfectly fits the "when X happens, notify Y" requirement.

The `PrintObserver` logs every transaction to the console, while `LowBalanceAlertObserver` triggers an alert when the balance drops below a configurable threshold. The beauty of this pattern is that the Balance class doesn't need to know anything about what the observers do with the notification. It simply calls `update()` on each registered observer.

The main challenge was implementing the threshold logic correctly. The alert should only trigger on the transition from above to below the threshold, not continuously while below it. I solved this by tracking the previous state (`_was_above_threshold`) and only triggering when crossing the boundary downward.

### 3. Adapter Pattern (TransactionAdapter)

The Adapter pattern converts an interface into another interface that clients expect. In this project, I used it to integrate external freelance income data (which comes in a different format) into our internal Transaction system.

The `ExternalFreelanceIncome` class represents data from a third party freelance platform with fields like `invoice_id` and `description`. The `TransactionAdapter` wraps this external object and provides a `to_transaction()` method that converts it to our standard `Transaction` format.

This pattern was straightforward to implement, but the trade off is that some information gets lost in translation. The invoice ID and description from the external source aren't preserved in the basic Transaction object. In a production system, I would extend the Transaction class to store this metadata.

### 4. Factory Pattern (TransactionFactory)

For the fourth pattern, I chose the Factory pattern. This was a deliberate choice because it complements the other patterns nicely and addresses a real concern: centralizing object creation logic.

The `TransactionFactory` provides static methods like `create_income()`, `create_expense()`, and `from_external()`. This gives us several benefits:

First, it validates input before creating objects. If someone tries to create a transaction with zero or negative amount, the factory raises a clear error. Without the factory, this validation would need to be duplicated everywhere transactions are created.

Second, it provides a cleaner API. Instead of remembering `Transaction(100, TransactionCategory.INCOME)`, developers can write `TransactionFactory.create_income(100)`, which is more readable and less error prone.

Third, it makes the code easier to extend. If we later need to add logging, caching, or different transaction types, we only need to modify the factory.

## Challenges and Lessons Learned

The biggest challenge was getting the Observer pattern's threshold logic right. Initially, the alert was triggering multiple times while the balance stayed below threshold. Understanding that I needed to track the "transition" rather than just the "state" was a key insight.

Another challenge was ensuring proper test isolation with the Singleton. Since Python doesn't restart between tests, the same Balance instance carries over. The `reset()` method was essential for reliable testing.

Working with these patterns reinforced an important lesson: design patterns aren't about following rules blindly. They're tools that solve specific problems. The Singleton makes sense for Balance because we genuinely need one source of truth. The Observer makes sense because we want loose coupling between the balance and its watchers. Choosing patterns that fit the problem, rather than forcing patterns where they don't belong, is what makes code maintainable.

## Potential Improvements

If I were to extend this project, I would consider:

1. Adding the Command pattern for undo/redo functionality on transactions
2. Implementing a Strategy pattern for different budgeting approaches
3. Using Decorators for transaction logging and validation
4. Adding persistence so the balance survives between program runs

Overall, this project provided a solid foundation for understanding how design patterns work together in a real application.
