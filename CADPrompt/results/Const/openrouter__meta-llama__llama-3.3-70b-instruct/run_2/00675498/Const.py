from cadquery import cq

# Create a rectangular base with specified dimensions.
rect = cq.Workplane("XY").rect(0.75, 0.664347)

# Sketch a right trapezoid with specified dimensions.
trap = (cq.Workplane("XY")
       .moveTo(0, 0)
       .line(0.280836, 0)
       .line(0, 0.374227)
       .line(0.282, 0)
       .close()
       .extrude(0.664347)  # Extrude the trapezoid before union
       )

# Attach the longer base of the trapezoid to one end of the rectangle.
# We will position the trapezoid at the end of the rectangle.
assembly = rect.union(trap.translate((0.75-0.562673, 0)))

# Extrude the entire sketch to form a tiered, rectangular object.
result = assembly

# Save the result to an STL file.
result.val().exportStl("Const.stl")