from cadquery import cq

# Step 1: Create a rectangular base with dimensions 0.75 units by 0.664347 units.
rect = cq.Workplane("XY").rect(0.75, 0.664347).extrude(0.664347)

# Step 2: Sketch a right trapezoid with a height of 0.374227 units and bases of 0.280836 units and 0.562673 units.
trapezoid = (
    cq.Workplane("XY")
    .moveTo(0, 0)
    .lineTo(0.280836, 0)
    .lineTo(0.562673, 0.374227)
    .lineTo(0, 0.374227)
    .close()
).extrude(0.664347)

# Step 3: Attach the longer base of the trapezoid to one end of the rectangle.
combined = rect.union(trapezoid.translate((0.75 - 0.562673, 0)))

# Export the result as an STL file
combined.val().exportStl("Const.stl")