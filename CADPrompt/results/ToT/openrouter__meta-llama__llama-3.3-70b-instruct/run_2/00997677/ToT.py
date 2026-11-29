from cadquery import cq

def create_inverted_table():
    # Create the base rectangle
    base_rect = cq.Workplane("XY").rect(1.5, 0.75).extrude(0.034954)

    # Create the smaller rectangles for the columns
    col_rect = cq.Workplane("XY").rect(0.35911, 0.581568).extrude(0.699153)

    # Place the columns symmetrically at each end of the base rectangle
    col1 = col_rect.translate((0.5 * (1.5 - 2 * 0.055864 - 0.35911), 0, 0))
    col2 = col_rect.translate((0.5 * (-1.5 + 2 * 0.055864 + 0.35911), 0, 0))

    # Create the assembly
    assembly = base_rect.union(col1).union(col2)

    # Translate the assembly so that the base of the columns aligns with the bottom of the base rectangle
    final_assembly = assembly.translate((0, 0, -0.034954))

    return final_assembly

# Save the output as an STL file
result = create_inverted_table()
result.val().exportStl("ToT.stl")