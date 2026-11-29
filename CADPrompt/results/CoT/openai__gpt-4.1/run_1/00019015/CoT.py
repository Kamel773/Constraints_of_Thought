import cadquery as cq

# Cylinder parameters
cyl_height = 0.468766
cyl_diameter = 1.31858

# Rectangular prism parameters
prism_length = 1.5
prism_width = 0.1875
prism_height = 0.075

# Create the cylinder
cylinder = cq.Workplane("XY").circle(cyl_diameter / 2).extrude(cyl_height)

# Compute the Z position for the bottom of the prism (on top of the cylinder)
prism_z_pos = cyl_height

# Create the rectangular prism, centered above the cylinder
prism = (
    cq.Workplane("XY")
    .box(prism_length, prism_width, prism_height)
    .translate((0, 0, prism_z_pos + prism_height / 2))
)

# Combine both shapes
result = cylinder.union(prism)

# Export the final object as STL
result.val().exportStl("CoT.stl")