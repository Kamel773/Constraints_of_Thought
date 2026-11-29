from cadquery import cq

# Create a sketch of a rectangle
rect = cq.Workplane("XY").rect(0.75, 0.664347).extrude(0.664347)

# Create a sketch of a right trapezoid
trap = (
    cq.Workplane("XY")
    .moveTo(0,0)
    .lineTo(0.280836,0)
    .lineTo(0.562673, 0.374227)
    .lineTo(0, 0.374227)
    .close()
).extrude(0.664347)

# Attach the longer base of the trapezoid to one end of the rectangle
combined = rect.union(trap.translate((0.75 - 0.562673, 0)))

# Save the result as an STL file
combined.val().exportStl("CoT.stl")