from algopy.structures.nodes import DoublyLinkedNode, SinglyLinkedNode


class TestSinglyLinkedNode:
    def test_node_creation(self):
        node = SinglyLinkedNode(10)
        assert node.value == 10
        assert node.next is None

    def test_node_with_next(self):
        next_node = SinglyLinkedNode(20)
        node = SinglyLinkedNode(10, next_node)
        assert node.value == 10
        assert node.next == next_node
        assert node.next.value == 20

    def test_node_with_different_types(self):
        str_node = SinglyLinkedNode("hello")
        float_node = SinglyLinkedNode(3.14)
        assert str_node.value == "hello"
        assert float_node.value == 3.14


class TestDoublyLinkedNode:
    def test_node_creation(self):
        node = DoublyLinkedNode(10)
        assert node.value == 10
        assert node.next is None
        assert node.prev is None

    def test_node_with_next_and_prev(self):
        prev_node = DoublyLinkedNode(5)
        next_node = DoublyLinkedNode(15)
        node = DoublyLinkedNode(10, next_node, prev_node)
        assert node.value == 10
        assert node.next == next_node
        assert node.prev == prev_node
        assert node.next.value == 15
        assert node.prev.value == 5

    def test_node_with_different_types(self):
        str_node = DoublyLinkedNode("hello")
        float_node = DoublyLinkedNode(3.14)
        assert str_node.value == "hello"
        assert float_node.value == 3.14
