from cadquery import Assembly, Color, Location, Vector, Workplane


# Create a new assembly
assy = Assembly()

# Create the main rectangular block
main_rect = (Workplane("XY").rect(0.75, 0.5)
               .extrude(0.75))

# Create the smaller rectangular cutout
small_rect = (Workplane("XY").rect(0.25, 0.5)
               .translate(Vector(0.25, 0, 0))
               .extrude(-0.25))

# Subtract the cutout from the main block to form the 'U' shape
result = main_rect.cut(small_rect)

# Save the result to an STL file
result.val().exportStl("CoT.stl")