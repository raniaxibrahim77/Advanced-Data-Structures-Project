class BSTNode:
    def __init__(self, species_name, description):
        self.key = species_name
        self.description = description
        self.left = None
        self.right = None


class BinarySearchTree:
    def __init__(self):
        self.root = None

    def insert(self, species_name, description):
        """Inserts a new species alphabetically into the encyclopedia."""
        if self.root is None:
            self.root = BSTNode(species_name, description)
        else:
            self._insert_recursive(self.root, species_name, description)

    def _insert_recursive(self, current_node, species_name, description):
        if species_name.lower() < current_node.key.lower():
            if current_node.left is None:
                current_node.left = BSTNode(species_name, description)
            else:
                self._insert_recursive(current_node.left, species_name, description)
        elif species_name.lower() > current_node.key.lower():
            if current_node.right is None:
                current_node.right = BSTNode(species_name, description)
            else:
                self._insert_recursive(current_node.right, species_name, description)

    def search(self, species_name):
        """Searches for a species and returns its description."""
        return self._search_recursive(self.root, species_name)

    def _search_recursive(self, current_node, species_name):
        if current_node is None:
            return "Species not found in the encyclopedia."

        if species_name.lower() == current_node.key.lower():
            return current_node.description

        if species_name.lower() < current_node.key.lower():
            return self._search_recursive(current_node.left, species_name)
        else:
            return self._search_recursive(current_node.right, species_name)