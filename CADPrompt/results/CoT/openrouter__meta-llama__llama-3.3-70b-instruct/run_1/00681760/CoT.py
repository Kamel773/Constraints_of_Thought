from cadquery import cq

# Define the rectangle
rect = cq.Workplane("XY").rect(0.525, 0.75, forConstruction=True)

# Define the trapezium
trap = (
    cq.Workplane("XY")
    .moveTo(-0.1125, 0.225)
    .lineTo(0.1125, 0.225)
    .lineTo(0.1125, -0.225)
    .lineTo(-0.1125, -0.225)
    .close()
    .extrude(0.75)
)

# Attach the trapezium to the rectangle
result = (
    cq.Workplane("XY")
    .rect(0.525, 0.75, forConstruction=False)
    .extrude(-0.1125)
    .union(trap.translate((0, 0, -0.1125)))
)

# Save the result as an STL file
result.val().exportStl("CoT.stl")