import cadquery as cq

# Cylinder parameters
cyl_height = 0.468766
cyl_diameter = 1.31858

# Prism parameters
prism_length = 1.5
prism_width = 0.1875
prism_height = 0.075

# Create the cylinder
cylinder = cq.Workplane("XY").circle(cyl_diameter / 2).extrude(cyl_height)

# Calculate the top Z position for placing the prism
prism_z = cyl_height + prism_height / 2

# Create the rectangular prism and position it
prism = (
    cq.Workplane("XY")
    .box(prism_length, prism_width, prism_height)
    .translate((0, 0, prism_z))
)

# Combine the cylinder and prism
result = cylinder.union(prism)

# Export to STL
result.val().exportStl("ToT.stl")