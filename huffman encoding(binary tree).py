class Node:
    def __init__(self, char, freq):
        self.char = char
        self.freq = freq
        self.left = None
        self.right = None


def huffman_encoding(data):
    freq = {}

    # Calculate character frequencies
    for ch in data:
        freq[ch] = freq.get(ch, 0) + 1

    # Create leaf nodes
    nodes = [Node(ch, f) for ch, f in freq.items()]

    # Build Huffman Tree
    while len(nodes) > 1:

        # Sort nodes by frequency
        nodes.sort(key=lambda x: x.freq)

        # Select two minimum frequency nodes
        left = nodes.pop(0)
        right = nodes.pop(0)

        # Create new internal node
        new_node = Node(None, left.freq + right.freq)
        new_node.left = left
        new_node.right = right

        # Insert new node
        nodes.append(new_node)

    # Generate Huffman Codes
    codes = {}

    def generate_codes(root, code):
        if root is None:
            return

        if root.char is not None:
            codes[root.char] = code if code else "0"
            return

        generate_codes(root.left, code + "0")
        generate_codes(root.right, code + "1")

    generate_codes(nodes[0], "")

    print("Huffman Codes:")
    for ch, code in codes.items():
        print(ch, ":", code)

    encoded = ''.join(codes[ch] for ch in data)
    print("Encoded String:", encoded)


# Main Program
data = input("Enter a string: ")
huffman_encoding(data)