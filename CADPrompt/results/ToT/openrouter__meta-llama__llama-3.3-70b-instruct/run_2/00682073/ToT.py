from cadquery import cq

def create_u_shape():
    # Create a rectangular sketch with dimensions 0.75 units in length, 0.5 units in width
    rect = cq.Workplane("XY").rect(0.75, 0.5)
    # Extrude it to a height of 0.75 units
    block = rect.extrude(0.75)
    # Sketch another rectangle with dimensions 0.25 units in length and 0.5 units in height
    cutout = cq.Workplane("XY").rect(0.25, 0.5).translate((0.75/2 - 0.25/2, 0))
    # Position this rectangle in the middle of the first rectangle, aligned with the top edge
    cutout = cutout.translate((0, 0, 0.75 - 0.5))
    # Negatively extrude this smaller rectangle by 0.25 units to create a cutout in the original rectangular block
    cutout = cutout.extrude(-0.25)
    # Create a "U" shape by subtracting the cutout from the block
    u_shape = block.cut(cutout)
    return u_shape

# Save the output with .val().exportStl("ToT.stl")
result = create_u_shape()
result.val().exportStl("ToT.stl")