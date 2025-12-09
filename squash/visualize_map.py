
def visualize_map(filename, output_filename):
    with open(filename, "rb") as f:
        data = f.read()
    
    # Mapping bytes to printable characters
    # 0 -> ' ' (Space)
    # 1 -> '#' (Wall?)
    # 2 -> '@'
    # 3 -> 'O'
    # 4 -> '+'
    # 5 -> '='
    # 6 -> '*'
    # 7-255 -> '.' or check specific needs
    
    chars = {
        0: ' ',
        1: '#',
        2: '@',
        3: 'O', 
        4: '+',
        5: '=',
        6: '*',
        9: '\t', # Keep tabs
        10: '\n' # Keep newlines
    }
    
    with open(output_filename, "w", encoding="utf-8") as out:
        for byte in data:
            char = chars.get(byte, '?') # '?' for unknown
            if byte > 10 and byte < 32:
                 # Map other control chars to visible if needed, or stick to '?'
                 char = '?'
            out.write(char)
            
    print(f"Map extracted to {output_filename}")

if __name__ == "__main__":
    visualize_map("medium.dat", "extracted_map.txt")
