class ShopError(Exception):
    """Base class for all errors in the shop package."""

class InvalidItemError(ShopError):
    """Raised when an item has invalid data."""

class ItemNotFoundError(ShopError):
    """Raised when an item does not exist."""
