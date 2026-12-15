import heapq

def huffman_encoding(data):

    if not data:
        print("Empty input!")
        return

    freq = {}

    # Calculate frequency
    for ch in data:
        freq[ch] = freq.get(ch, 0) + 1

    heap = []
    counter = 0

    # Create Min-Heap
    for ch, f in freq.items():
        heapq.heappush(heap, (f, counter, ch, None, None))
        counter += 1

    # Build Huffman Tree
    while len(heap) > 1:

        left = heapq.heappop(heap)
        right = heapq.heappop(heap)

        new_node = (
            left[0] + right[0],
            counter,
            None,
            left,
            right
        )

        heapq.heappush(heap, new_node)
        counter += 1

    root = heap[0]

    # Generate Huffman Codes
    codes = {}

    def generate_codes(node, code):

        if node[2] is not None:
            codes[node[2]] = code if code else "0"
            return

        generate_codes(node[3], code + "0")
        generate_codes(node[4], code + "1")

    generate_codes(root, "")

    print("\nHuffman Codes:")
    for ch, code in codes.items():
        print(ch, ":", code)

    encoded = ''.join(codes[ch] for ch in data)

    print("\nEncoded String:", encoded)


# Main Program
data = input("Enter a string: ")
huffman_encoding(data)