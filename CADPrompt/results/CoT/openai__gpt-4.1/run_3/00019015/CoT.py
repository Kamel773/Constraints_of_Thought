import cadquery as cq

# Cylinder parameters
cyl_diameter = 1.31858
cyl_height = 0.468766

# Prism parameters
prism_length = 1.5
prism_width = 0.1875
prism_height = 0.075

# Create the cylinder
cyl = cq.Workplane("XY").circle(cyl_diameter / 2).extrude(cyl_height)

# Calculate the Z position for the prism (on top of the cylinder)
prism_z = cyl_height + prism_height / 2

# Create the rectangular prism and position it
prism = (
    cq.Workplane("XY")
    .box(prism_length, prism_width, prism_height)
    .translate((0, 0, prism_z))
)

# Combine the two shapes
result = cyl.union(prism)

# Export the result as an STL file
result.val().exportStl("CoT.stl")
