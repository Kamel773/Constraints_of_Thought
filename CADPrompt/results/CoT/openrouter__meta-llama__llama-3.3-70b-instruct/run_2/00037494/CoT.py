from cadquery import cq

# Create a workplane in the X-Z plane
workplane = cq.Workplane('XZ')

# Create the outer square
outer_square = workplane.rect(0.23077, 0.23077)

# Extrude the outer square along the Y-axis
outer_extrude = outer_square.extrude(0.75)

# Create the inner square
inner_square = workplane.rect(0.18462, 0.18462)

# Extrude the inner square negatively along the Y-axis to create a hole
inner_extrude = inner_square.extrude(-0.75)

# Create the rectangular pipe by subtracting the inner extrude from the outer extrude
pipe = outer_extrude.cut(inner_extrude)

# Save the result as an STL file
pipe.val().exportStl("CoT.stl")