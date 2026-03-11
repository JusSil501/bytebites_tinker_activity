# ByteBites UML-Style Class Diagram

## Class Diagram

```
+---------------------------+
|         Customer          |
+---------------------------+
| - name: str               |
| - purchase_history: list  |
+---------------------------+
| + is_valid_user(): bool   |
+---------------------------+

+-------------------------------+
|          MenuItem             |
+-------------------------------+
| - name: str                   |
| - price: float                |
| - category: str               |
| - popularity_rating: float    |
+-------------------------------+
| (no methods beyond __init__)  |
+-------------------------------+

+------------------------------------------+
|                  Menu                    |
+------------------------------------------+
| - items: list[MenuItem]                  |
+------------------------------------------+
| + add_item(item: MenuItem): None         |
| + filter_by_category(cat: str): list     |
| + sort_by_popularity(): list             |
| + get_all_items(): list                  |
+------------------------------------------+

+------------------------------------------+
|                  Order                   |
+------------------------------------------+
| - customer: Customer                     |
| - items: list[MenuItem]                  |
+------------------------------------------+
| + add_item(item: MenuItem): None         |
| + calculate_total(): float               |
+------------------------------------------+
```

## Relationships

- A **Customer** places an **Order**.
- An **Order** contains one or more **MenuItems**.
- A **Menu** manages the full catalog of **MenuItems**.

## Design Notes

- `Customer.purchase_history` stores a list of past `Order` objects (or order IDs for simplicity).
- `Customer.is_valid_user()` returns `True` if the customer has a non-empty name.
- `Menu.filter_by_category()` does a case-insensitive match on `MenuItem.category`.
- `Menu.sort_by_popularity()` returns items sorted descending by `popularity_rating` (does not mutate the internal list).
- `Order.calculate_total()` sums the `price` of every `MenuItem` in the order; returns `0.0` for an empty order.
