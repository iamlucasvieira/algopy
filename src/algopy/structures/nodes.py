"""Linked list implementations."""

from dataclasses import dataclass
from typing import Generic, TypeVar

T = TypeVar("T")


@dataclass
class SinglyLinkedNode(Generic[T]):
    """A node in a linked list."""

    value: T
    next: "SinglyLinkedNode[T] | None" = None

    @classmethod
    def from_list(cls, values: list[T]) -> "SinglyLinkedNode[T] | None":
        """Create a singly linked list from a list of values."""
        if not values:
            return None
        head = cls(values[0])
        current = head
        for value in values[1:]:
            new_node = cls(value)
            current.next = new_node
            current = new_node
        return head


@dataclass
class DoublyLinkedNode(Generic[T]):
    """A node in a doubly linked list."""

    value: T
    next: "DoublyLinkedNode[T] | None" = None
    prev: "DoublyLinkedNode[T] | None" = None

    @classmethod
    def from_list(cls, values: list[T]) -> "DoublyLinkedNode[T] | None":
        """Create a doubly linked list from a list of values."""
        if not values:
            return None
        head = cls(values[0])
        current = head
        for value in values[1:]:
            new_node = cls(value)
            current.next = new_node
            new_node.prev = current
            current = new_node
        return head
