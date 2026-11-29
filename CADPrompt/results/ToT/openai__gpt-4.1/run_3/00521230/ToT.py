import cadquery as cq

# Parameters
d_cyl = 0.02262      # Cylinder diameter
h_cyl = 0.75         # Cylinder height
d_hole = 0.015476    # Hole diameter
r_cyl = d_cyl/2      # Cylinder radius

# Hole positions (distances from respective edges)
top_edge_offset = 0.004167
bottom_edge_offset1 = 0.123228
bottom_edge_offset2 = 0.06399

# Z positions (height from bottom)
hole1_z = h_cyl - top_edge_offset  # Near top
hole2_z = bottom_edge_offset1      # Near bottom, farther
hole3_z = bottom_edge_offset2      # Near bottom, closer

# Make main cylinder
result = cq.Workplane("XY").circle(r_cyl).extrude(h_cyl)

# All holes are through, so we will cut them across (perpendicular to axis)
# We'll make the holes go along the X direction, at the specified Z heights

# Hole 1 (near top)
result = result.faces(">Z").workplane(origin=(0,0,hole1_z - h_cyl)).hole(d_hole)
# Hole 2 (near bottom, farther from bottom)
result = result.faces(">Z").workplane(origin=(0,0,hole2_z - h_cyl)).hole(d_hole)
# Hole 3 (near bottom, closer to bottom)
result = result.faces(">Z").workplane(origin=(0,0,hole3_z - h_cyl)).hole(d_hole)

# Rotate and translate for proper orientation
# For example, rotate so the cylinder lies along Y axis, and move to (0,0,0)
result = result.rotate((0,0,0), (1,0,0), 90)

# Export
result.val().exportStl("ToT.stl")