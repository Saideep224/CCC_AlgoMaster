import heapq
from collections import Counter

class HuffmanNode:
    def __init__(self, char, freq):
        self.char = char
        self.freq = freq
        self.left = None
        self.right = None
    
    def __lt__(self, other):
        return self.freq < other.freq


def build_huffman_tree(text):
    """Build Huffman Tree using Greedy approach"""
    frequency = Counter(text)
    heap = [HuffmanNode(char, freq) for char, freq in frequency.items()]
    heapq.heapify(heap)
    
    while len(heap) > 1:
        left = heapq.heappop(heap)
        right = heapq.heappop(heap)
        
        merged = HuffmanNode(None, left.freq + right.freq)
        merged.left = left
        merged.right = right
        
        heapq.heappush(heap, merged)
    
    return heap[0] if heap else None


def generate_codes(node, code="", codes={}):
    """Generate Huffman codes for each character"""
    if node is None:
        return
    
    if node.char is not None:
        codes[node.char] = code if code else "0"
    
    generate_codes(node.left, code + "0", codes)
    generate_codes(node.right, code + "1", codes)
    
    return codes


def huffman_encoding(text):
    """
    Greedy Algorithm - Huffman Coding
    
    Time Complexity: O(n log n)
    Space Complexity: O(n)
    """
    print("\n" + "="*55)
    print("         HUFFMAN CODING (GREEDY)")
    print("="*55)
    print(f"\n📝 Input Text: '{text}'")
    print(f"📏 Original Length: {len(text)} characters")
    
    # Build tree and generate codes
    root = build_huffman_tree(text)
    codes = generate_codes(root, "", {})
    
    # Display frequency and codes
    frequency = Counter(text)
    print(f"\n{'Char':<10}{'Freq':<10}{'Code':<15}{'Bits'}")
    print("-"*45)
    
    original_bits = 0
    compressed_bits = 0
    
    for char in sorted(codes.keys()):
        freq = frequency[char]
        code = codes[char]
        original_bits += freq * 8  # ASCII = 8 bits
        compressed_bits += freq * len(code)
        
        display_char = char if char != ' ' else 'SPACE'
        print(f"{display_char:<10}{freq:<10}{code:<15}{len(code)}")
    
    # Encode the text
    encoded_text = ''.join(codes[char] for char in text)
    
    print("-"*45)
    print(f"\n📊 Compression Statistics:")
    print(f"   Original Size  : {original_bits} bits ({original_bits//8} bytes)")
    print(f"   Compressed Size: {compressed_bits} bits ({compressed_bits//8:.1f} bytes)")
    print(f"   Compression    : {((original_bits-compressed_bits)/original_bits)*100:.1f}%")
    print(f"\n🔤 Encoded Text: {encoded_text[:50]}...")
    print(f"\n📖 Huffman Codes:")
    for char, code in sorted(codes.items()):
        display_char = char if char != ' ' else 'SPACE'
        print(f"   '{display_char}': {code}")
    
    return encoded_text, codes


def run_huffman():
    text = "hello world this is huffman coding algorithm"
    huffman_encoding(text)


if __name__ == "__main__":
    run_huffman()
