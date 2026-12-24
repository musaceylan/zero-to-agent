"""Offline exercise 132 — Intent-shaped tools."""

orders = {7: {"status": "shipped", "address": "private"}}
def order_status(key):
    return orders[key]["status"]

print(order_status(7))
