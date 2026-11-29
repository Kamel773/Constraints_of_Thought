import cadquery as cq

# Cylinder parameters
cyl_height = 0.468766
cyl_diameter = 1.31858

# Box parameters
box_length = 1.5
box_width = 0.1875
box_height = 0.075

# Create the cylinder
cylinder = cq.Workplane("XY").circle(cyl_diameter/2).extrude(cyl_height)

# Calculate box Z position (on top of cylinder)
box_z_pos = cyl_height + box_height/2

# Create the box and position it
box = cq.Workplane("XY").box(box_length, box_width, box_height).translate((0, 0, box_z_pos))

# Combine the two solids
result = cylinder.union(box)

# Export to STL
result.val().exportStl("ToT.stl")