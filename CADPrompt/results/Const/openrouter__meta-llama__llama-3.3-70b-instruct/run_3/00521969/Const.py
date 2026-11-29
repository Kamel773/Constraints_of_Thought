from cadquery import cq

def create_rounded_square():
    # Create a rectangular base plate with specified dimensions
    length = 0.74999
    width = 0.73843
    base_plate = cq.Workplane("XY").rect(length, width)

    # Extrude the rectangular base plate to a specified height
    height = 0.11078
    extruded_plate = base_plate.extrude(height)

    # Apply a fillet to the edges of the extruded rectangle
    fillet_radius = 0.038
    rounded_square = extruded_plate.fillet(fillet_radius)

    return rounded_square

result = create_rounded_square().val()
result.exportStl("Const.stl")