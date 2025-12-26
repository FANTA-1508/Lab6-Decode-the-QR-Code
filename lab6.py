def scanner(qrcode):
    size = 21
    

    def is_blocked(row, col):
        if row <= 8 and col <= 8: return True
        if row <= 8 and col >= 13: return True
        if row >= 13 and col <= 8: return True
        if row == 6 or col == 6: return True
        return False

    bits = []
    i = size - 1 
    up = True  

    while i > 0:
        if i == 6: i -= 1

        col_right = i
        col_left = i - 1
        
        rows = range(size - 1, -1, -1) if up else range(0, size)

        for row in rows:
            if not is_blocked(row, col_right):
                bit = qrcode[row][col_right]
                if (row + col_right) % 2 == 0:
                    bit = 1 - bit 
                bits.append(bit)

            if not is_blocked(row, col_left):
                bit = qrcode[row][col_left]
                if (row + col_left) % 2 == 0:
                    bit = 1 - bit
                bits.append(bit)

        up = not up
        i -= 2

    length_bits = bits[4:12]
    
    if not length_bits: return ""
    
    length_str = "".join(map(str, length_bits))
    msg_length = int(length_str, 2)

    message = ""
    current_index = 12 
    
    for _ in range(msg_length):
        char_bits = bits[current_index : current_index + 8]
        if len(char_bits) < 8: break
            
        char_str = "".join(map(str, char_bits))
        message += chr(int(char_str, 2))
        current_index += 8

    return message
