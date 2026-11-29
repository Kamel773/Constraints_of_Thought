from cadquery import cq

def create_inverted_table():
    # Create the base rectangle
    base_rect = (cq.Workplane("XY")
                   .rect(1.5, 0.75)
                   .extrude(0.034954))

    # Create the smaller rectangles for the columns
    col_rect = (cq.Workplane("XY")
                 .rect(0.35911, 0.581568)
                 .extrude(0.699153))

    # Create the assembly by combining the base and columns
    assembly = (base_rect
                .union(col_rect.translate((0.5 - 0.055864 - 0.35911/2, 0, 0)))
                .union(col_rect.translate((-(0.5 - 0.055864 - 0.35911/2), 0, 0))))

    # Translate the assembly to align the columns with the base
    result = assembly.translate((0, 0, -0.699153 + 0.034954))

    return result

result = create_inverted_table()
print(result.val().exportStl("CoT.stl"))