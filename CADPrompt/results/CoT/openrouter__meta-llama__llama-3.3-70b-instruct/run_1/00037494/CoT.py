from cadquery import Assembly, Workplane

# Create a new CadQuery assembly
assembly = Assembly()

# Create a sketch of a square with dimensions 0.23077 by 0.23077units in the X-Z plane
outer_square = Workplane('XZ').rect(0.23077, 0.23077)

# Extrude the square 0.75 units along the Y-axis
outer_extrusion = outer_square.extrude(0.75)

# Create a sketch of a slightly smaller square, specifically 0.18462 by 0.18462 units
inner_square = Workplane('XZ').rect(0.18462, 0.18462)

# Extrude the smaller square negatively along the Y-axis by 0.75 units to create a hole in the original extrusion
inner_extrusion = inner_square.extrude(-0.75)

# Subtract the inner extrusion from the outer extrusion to create the rectangular pipe
pipe = outer_extrusion.cut(inner_extrusion)

# Save the output as an STL file
pipe.val().exportStl("CoT.stl")