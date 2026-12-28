
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class LinkedList:
    def __init__(self):
        self.head = None

    # Insert at beginning
    def insert_begin(self, data):
        new_node = Node(data)
        new_node.next = self.head
        self.head = new_node

    # Insert at end
    def insert_end(self, data):
        new_node = Node(data)

        if self.head is None:
            self.head = new_node
            return

        temp = self.head
        while temp.next:
            temp = temp.next

        temp.next = new_node

    # Insert at given position (1-based)
    def insert_position(self, data, pos):
        if pos < 1:
            print("Invalid Position!")
            return

        if pos == 1:
            self.insert_begin(data)
            return

        temp = self.head

        for i in range(pos - 2):
            if temp is None:
                print("Invalid Position!")
                return
            temp = temp.next

        if temp is None:
            print("Invalid Position!")
            return

        new_node = Node(data)
        new_node.next = temp.next
        temp.next = new_node

    # Delete by value
    def delete_value(self, value):
        temp = self.head

        if temp is None:
            print("List is Empty!")
            return

        if temp.data == value:
            self.head = temp.next
            print("Deleted:", value)
            return

        while temp.next:
            if temp.next.data == value:
                temp.next = temp.next.next
                print("Deleted:", value)
                return
            temp = temp.next

        print("Value not found!")

    # Delete by position (1-based)
    def delete_position(self, pos):
        if self.head is None or pos < 1:
            print("Invalid Position!")
            return

        if pos == 1:
            self.head = self.head.next
            print("Node deleted!")
            return

        temp = self.head

        for i in range(pos - 2):
            if temp.next is None:
                print("Invalid Position!")
                return
            temp = temp.next

        if temp.next is None:
            print("Invalid Position!")
            return

        temp.next = temp.next.next
        print("Node deleted!")

    # Search an element
    def search(self, value):
        temp = self.head
        pos = 1

        while temp:
            if temp.data == value:
                print("Element found at position:", pos)
                return
            temp = temp.next
            pos += 1

        print("Element not found!")

    # Display the list
    def display(self):
        temp = self.head

        if temp is None:
            print("List is Empty!")
            return

        while temp:
            print(temp.data, end=" -> ")
            temp = temp.next

        print("None")

    # Reverse the linked list
    def reverse(self):
        prev = None
        current = self.head

        while current:
            next_node = current.next
            current.next = prev
            prev = current
            current = next_node

        self.head = prev
        print("List Reversed!")


# Main Program
l = LinkedList()

while True:
    print("\n--- SINGLY LINKED LIST ---")
    print("1. Insert at Beginning")
    print("2. Insert at End")
    print("3. Insert at Position")
    print("4. Delete by Value")
    print("5. Delete by Position")
    print("6. Search")
    print("7. Display")
    print("8. Reverse")
    print("9. Exit")

    choice = int(input("Enter your choice: "))

    match choice:
        case 1:
            x = int(input("Enter value: "))
            l.insert_begin(x)

        case 2:
            x = int(input("Enter value: "))
            l.insert_end(x)

        case 3:
            x = int(input("Enter value: "))
            p = int(input("Enter position: "))
            l.insert_position(x, p)

        case 4:
            x = int(input("Enter value to delete: "))
            l.delete_value(x)

        case 5:
            p = int(input("Enter position to delete: "))
            l.delete_position(p)

        case 6:
            x = int(input("Enter value to search: "))
            l.search(x)

        case 7:
            l.display()

        case 8:
            l.reverse()

        case 9:
            print("Exiting...")
            break

        case _:
            print("Invalid Choice!")
