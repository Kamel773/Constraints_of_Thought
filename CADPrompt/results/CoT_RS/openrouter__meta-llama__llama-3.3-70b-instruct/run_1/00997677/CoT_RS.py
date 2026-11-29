from cadquery import cq


def create_inverted_table():
    # Create the base rectangle
    base_rect = cq.Workplane('XY').rect(1.5, 0.75).extrude(0.034954)

    # Create the smaller rectangles for the columns
    column_rect = cq.Workplane('XY').rect(0.35911, 0.581568).extrude(0.699153)

    # Calculate the position of the columns
    column_pos_x = (1.5 - 0.35911) / 2 +0.055864
    column_pos_y = (0.75 -0.581568) / 2+ 0.055864

    # Create the assembly by combining the base and columns
    assembly = base_rect.union(
        column_rect.translate((column_pos_x, column_pos_y, 0.034954))
    ).union(
        column_rect.translate((1.5- column_pos_x, column_pos_y, 0.034954))
    ).union(
        column_rect.translate((column_pos_x,0.75- column_pos_y, 0.034954))
    ).union(
        column_rect.translate((1.5- column_pos_x,0.75- column_pos_y, 0.034954))
    )

    # Translate the assembly so that the base of the columns aligns with the bottom of the base rectangle
    assembly = assembly.translate((0, 0, -0.699153 + 34954))

    return assembly

result = create_inverted_table()
result.val().exportStl("CoT_RS.stl")