import cadquery as cq

# Cylinder parameters
cylinder_height = 0.468766
cylinder_diameter = 1.31858

# Prism parameters
prism_length = 1.5
prism_width = 0.1875
prism_height = 0.075

# Create cylinder
cyl = cq.Workplane("XY").circle(cylinder_diameter / 2).extrude(cylinder_height)

# Calculate the position for the prism (centered on X and Y, sits on top of cylinder)
prism_z = cylinder_height / 2 + prism_height / 2

# Create prism and position it
prism = (cq.Workplane("XY")
         .box(prism_length, prism_width, prism_height)
         .translate((0, 0, prism_z)))

# Combine the two solids
result = cyl.union(prism)

# Export to STL
result.val().exportStl("ToT.stl")