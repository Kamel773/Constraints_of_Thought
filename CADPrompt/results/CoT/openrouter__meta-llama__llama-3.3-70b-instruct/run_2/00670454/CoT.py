from cadquery import cq

# Create a sketch of a rectangle
rect = cq.Workplane("XY").rect(1.125, 1.5)

# Extrude the rectangle to a height of 0.039474 units
obj = rect.extrude(0.039474)

# Add two small holes on the left side of the rectangle
holes = (
    cq.Workplane("XY")
    .circle(0.059211 / 2)
    .extrude(0.039474)
    .translate((0.108553, 0.098684, 0))
    + cq.Workplane("XY")
    .circle(0.059211 / 2)
    .extrude(0.039474)
    .translate((0.108553, 1.5 - 0.098684, 0))
)

# Subtract the holes from the object
obj = obj.cut(holes)

# Save the output as an STL file
obj.val().exportStl("CoT.stl")