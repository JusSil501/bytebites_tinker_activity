# ByteBites System Specification

## Client Feature Request

We need to build the backend logic for the ByteBites app. The system needs to manage our customers, tracking their names and their past purchase history so the system can verify they are real users.

These customers need to browse specific food items (like a "Spicy Burger" or "Large Soda"), so we must track the name, price, category, and popularity rating for every item we sell.

We also need a way to manage the full collection of items — a digital list that holds all items and lets us filter by category such as "Drinks" or "Desserts".

Finally, when a user picks items, we need to group them into a single transaction. This transaction object should store the selected items and compute the total cost.

---

## Candidate Classes

The four core nouns the system must model:

1. **Customer** — Represents a user of the app; stores their name and past purchase history; can be verified as a real user.
2. **MenuItem** — Represents a single food or drink item; stores name, price, category, and popularity rating.
3. **Menu** — A collection of all available MenuItems; supports filtering by category and sorting by popularity.
4. **Order** — A single transaction; holds a list of selected MenuItems and computes the total cost.
