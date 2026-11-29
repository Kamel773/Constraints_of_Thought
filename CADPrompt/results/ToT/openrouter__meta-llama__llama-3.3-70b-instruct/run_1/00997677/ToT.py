from cadquery import cq

def create_inverted_table():
    # Create the base rectangle
    base_rect = cq.Workplane('XY').rect(1.5, 0.75).extrude(0.034954)

    # Create the smaller rectangles for the columns
    column_rect = cq.Workplane('XY').rect(0.35911, 0.581568).extrude(0.699153)

    # Place the columns symmetrically at each end of the base rectangle
    assembly = (
        base_rect
       .union(
            column_rect.translate((0.5 - 0.35911/2 - 0.055864, 0, 0.034954))
        )
       .union(
            column_rect.translate((-0.5 + 0.35911/2 + 0.055864, 0, 0.034954))
        )
    )

    # Translate the entire assembly so that the base of the columns aligns with the bottom of the base rectangle
    result = assembly.translate((0, 0, -0.699153 + 0.034954))

    return result

result = create_inverted_table()
result.val().exportStl("ToT.stl")