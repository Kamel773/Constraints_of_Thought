from cadquery import cq

# Create a new CadQuery assembly
# assembly = cq.Assembly()  # This line is not needed in this case

# Create a sketch of a rectangle
rect = cq.Workplane("XY").rect(1.125, 1.5)

# Extrude the rectangle to a height of 0.039474 units
obj = rect.extrude(0.039474)

# Add two small holes on the left side of the rectangle
holes = (
    cq.Workplane("XY")
    .pushPoints([(0.108553, 0.98684), (0.108553, 1.5 - 0.98684)])
    .hole(0.059211 / 2)
)

# Subtract the holes from the object
result = obj.cut(holes)

# Save the result as an STL file
result.val().exportStl("CoT_RS.stl")