from cadquery import cq

def create_tiered_object():
    # Create a rectangle
    rect = cq.Workplane("XY").rect(0.525, 0.75, centered=True).extrude(0.1125)

    # Create a sketch of an isosceles trapezium
    trap = (cq.Workplane("XY")
             .moveTo(-0.2625, 0.1125/2)
             .lineTo(0.2625, 0.1125/2)
             .lineTo(0.15, -0.1125/2)
             .lineTo(-0.15, -0.1125/2)
             .close()
             .extrude(0.75))

    # Attach the smaller base of the trapezium to one of the longer edges of the rectangle
    # and adjust the position of the trapezium
    tiered_object = rect.union(trap.translate((0, -0.75/2 + 0.1125/2, 0)))

    return tiered_object

result = create_tiered_object()
print(result.val().exportStl("ToT.stl"))