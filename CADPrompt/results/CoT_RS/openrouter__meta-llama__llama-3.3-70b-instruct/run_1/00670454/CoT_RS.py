from cadquery import cq

# Create a sketch of a rectangle
rect = cq.Workplane("XY").rect(1.125, 1.5)

# Extrude the rectangle to a height of 0.039474 units
obj = rect.extrude(0.039474)

# Add two small holes on the left side of the rectangle
holes = (
    obj.faces("+Z").workplane().center(-0.108553, 0.098684).hole(0.059211 / 2)
    .faces("+Z").workplane().center(-0.108553, -0.098684).hole(0.059211 / 2)
)

# Combine the object and the holes
result = obj.cut(holes)

# Save the output as an STL file
result.val().exportStl("CoT_RS.stl")