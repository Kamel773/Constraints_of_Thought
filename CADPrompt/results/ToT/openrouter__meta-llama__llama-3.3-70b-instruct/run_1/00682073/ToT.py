from cadquery import cq

def create_u_shape():
    # Create a rectangular sketch with dimensions 0.75 units in length, 0.5 units in width, and extrude it to a height of 0.75 units
    result = (cq.Workplane("XY")
               .rect(0.75, 0.5)
               .extrude(0.75))

    # Sketch another rectangle with dimensions 0.25 units in length and 0.5 units in height
    # Position this rectangle in the middle of the first rectangle, aligned with the top edge
    cutout = (cq.Workplane("XY")
               .rect(0.25, 0.5)
               .center(0.75, 0)
               .translate((0, 0, 0.75))
               .extrude(-0.25))

    # Negatively extrude this smaller rectangle by 0.25 units to create a cutout in the original rectangular block
    result = result.cut(cutout)

    return result

# Save the output with .val().exportStl("ToT.stl")
result = create_u_shape()
result.val().exportStl("ToT.stl")