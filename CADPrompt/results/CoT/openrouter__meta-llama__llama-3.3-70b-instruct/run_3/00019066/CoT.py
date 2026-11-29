from cadquery import Workplane, Assembly

# Create a new CadQuery assembly
result = Assembly()

# Create the base rectangle
base_rect = Workplane("XY").rect(0.345, 0.0024).extrude(0.0024)

# Add the base rectangle to the assembly
result = result.add(base_rect)

# Create the small rectangular rod
rod = Workplane("XY").rect(0.00375, 0.75).extrude(0.0075)

# Translate the rod to the corner of the rectangle and add it to the assembly
result = result.add(rod.translate((0, 0, 0.0024)))

# Save the result as an STL file
result.val().exportStl("CoT.stl")