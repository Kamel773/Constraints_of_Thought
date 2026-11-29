from cadquery import cq

# Create a rectangle
rect = cq.Workplane("XY").rect(0.525, 0.75, forConstruction=True)

# Create a sketch of an isosceles trapezium
trap = (
    cq.Workplane("XY")
    .moveTo(0,0)
    .lineTo(0.525,0)
    .lineTo(0.525 - (0.525 - 0.3) / 2, 0.1125)
    .lineTo((0.525 - 0.3) / 2, 0.1125)
    .close()
)

# Attach the smaller base of the trapezium to one of the longer edges of the rectangle
assembly = (
    trap
    .translate((0,0.75/ 2 + 0.1125 / 2))
)

# Extrude this entire sketch by the width of the rectangle to form the 3D object
result = (
    assembly
    .extrude(0.75)
)

# Save the result
result.val().exportStl("CoT_RS.stl")