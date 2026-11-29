import cadquery as cq

# Cylinder parameters
cyl_height = 0.468766
diameter = 1.31858
radius = diameter / 2.0

# Prism parameters
prism_length = 1.5
prism_width = 0.1875
prism_height = 0.075

# Create the cylinder
cylinder = cq.Workplane("XY").circle(radius).extrude(cyl_height)

# Calculate the position to place the rectangular prism
prism_z = cyl_height + prism_height / 2.0  # The bottom of the prism sits on top of the cylinder

# Create the rectangular prism and position it
prism = (cq.Workplane("XY")
         .box(prism_length, prism_width, prism_height)
         .translate((0, 0, prism_z)))

# Combine the cylinder and the prism
result = cylinder.union(prism)

# Export as STL
result.val().exportStl("CoT_RS.stl")
