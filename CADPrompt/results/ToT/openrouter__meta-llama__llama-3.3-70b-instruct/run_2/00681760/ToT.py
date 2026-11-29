from cadquery import cq

def create_tiered_object():
    # Create a rectangle
    rect = cq.Workplane("XY").rect(0.525, 0.75).extrude(0.1125)

    # Create a sketch of an isosceles trapezium
    trap = (cq.Workplane("XY")
             .moveTo(0, 0)
             .lineTo(0.525, 0)
             .lineTo(0.525 + (0.525 - 0.3) / 2, 0.1125)
             .lineTo((0.525 - 0.3) / 2, 0.1125)
             .close()
             .extrude(0.75, combine=True))

    # Attach the smaller base of the trapezium to one of the longer edges of the rectangle
    # and adjust the position of the trapezium
    assembly = rect.union(trap.translate((0, -0.75 / 2 + (0.525 - 0.3) / 2, 0)))

    return assembly

result = create_tiered_object()
result.val().exportStl("ToT.stl")