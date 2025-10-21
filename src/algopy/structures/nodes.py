"""Linked list implementations."""

from dataclasses import dataclass
from typing import Generic, TypeVar

T = TypeVar("T")


@dataclass
class SinglyLinkedNode(Generic[T]):
    """A node in a linked list."""

    value: T
    next: "SinglyLinkedNode[T] | None" = None


@dataclass
class DoublyLinkedNode(Generic[T]):
    """A node in a doubly linked list."""

    value: T
    next: "DoublyLinkedNode[T] | None" = None
    prev: "DoublyLinkedNode[T] | None" = None
