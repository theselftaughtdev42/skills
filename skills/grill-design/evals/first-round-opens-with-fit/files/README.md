# Shopfront

An online store. Customers browse products, add them to a basket and place orders.
Orders are picked and shipped from a single warehouse. Customers can see their
order history and each order's status (placed, picked, shipped, delivered).

Code lives in `shopfront/`: `orders.py` (the Order model and its status changes),
`warehouse.py` (picking and shipping), `payments.py` (charging the customer) and
`api.py` (HTTP handlers).
