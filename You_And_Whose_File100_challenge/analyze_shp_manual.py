import struct

with open("you_and_whose_file.shp", "rb") as f:
    # Read file header
    header = f.read(100)
    file_code, _, _, _, _, _, _, file_length, version, shape_type, _, _, _, _, _, _, _, _, _, _, _, _, _, _, _ = struct.unpack(">IIIIIIIIIIIIIIIIIIIIIIIII", header)

    print(f"File Code: {file_code}")
    print(f"File Length: {file_length * 2} bytes")
    print(f"Version: {version}")
    print(f"Shape Type: {shape_type}")

    while f.tell() < file_length * 2:
        # Read record header
        record_header = f.read(8)
        if not record_header:
            break
        record_number, content_length = struct.unpack(">II", record_header)

        # Read record content
        record_content = f.read(content_length * 2)
        shape_type = struct.unpack("<I", record_content[:4])[0]

        if shape_type == 3: # PolyLine
            num_parts, num_points = struct.unpack("<II", record_content[36:44])
            points_offset = 44 + (num_parts * 4)
            points = []
            for i in range(num_points):
                point_offset = points_offset + (i * 16)
                x, y = struct.unpack("<dd", record_content[point_offset:point_offset+16])
                points.append((x, y))
            print(f"Record {record_number}: {points}")