from cadquery import cq

def create_part():
    # Define the rectangle
    rect = cq.Workplane("XY").rect(1.5, 0.017559).extrude(0.546823)

    # Define the holes
    hole_diameter = 0.301003
    hole1 = cq.Workplane("XY").circle(hole_diameter / 2).extrude(0.546823)
    hole2 = hole1.translate((hole_diameter + 0.050167, 0, 0))
    hole3 = hole2.translate((hole_diameter + 0.050167, 0, 0))

    # Position the holes near the top left corner of the rectangle
    hole1 = hole1.translate((0.446488 - hole_diameter / 2, 0.017559 - 0.050167 - hole_diameter / 2, 0))
    hole2 = hole2.translate((0.446488 - hole_diameter / 2, 0.017559 - 0.050167 - hole_diameter / 2, 0))
    hole3 = hole3.translate((0.446488 - hole_diameter / 2, 0.017559 - 0.050167 - hole_diameter / 2, 0))

    # Cut out the holes from the rectangle
    part = rect.cut(hole1).cut(hole2).cut(hole3)

    # Rotate the part 180 degrees around the Z-axis
    part = part.rotate((0, 0, 0), (0, 0, 1), 180)

    return part

# Create and export the part
result = create_part().val().exportStl("ToT.stl")