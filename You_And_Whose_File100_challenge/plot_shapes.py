import struct
import matplotlib.pyplot as plt

with open("you_and_whose_file.shp", "rb") as f:
    # Skip header
    f.read(100)

    while True:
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
            
            for part in range(num_parts):
                part_offset = 44 + (part * 4)
                start_index = struct.unpack("<I", record_content[part_offset:part_offset+4])[0]
                if part + 1 < num_parts:
                    next_part_offset = 44 + ((part + 1) * 4)
                    end_index = struct.unpack("<I", record_content[next_part_offset:next_part_offset+4])[0]
                else:
                    end_index = num_points

                points = []
                for i in range(start_index, end_index):
                    point_offset = points_offset + (i * 16)
                    x, y = struct.unpack("<dd", record_content[point_offset:point_offset+16])
                    points.append((x, y))
                
                x_coords = [p[0] for p in points]
                y_coords = [p[1] for p in points]
                plt.plot(x_coords, y_coords)

plt.savefig("shapes.png")