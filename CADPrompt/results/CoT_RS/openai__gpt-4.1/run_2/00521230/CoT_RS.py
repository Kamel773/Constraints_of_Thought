import cadquery as cq

# Cylinder dimensions
cyl_diam = 0.02262
cyl_height = 0.75

# Hole dimensions
hole_diam = 0.015476

# Distances from the edge for each hole
# (from description)
hole_top_edge_dist = 0.004167     # Near the top
hole_bot_edge1_dist = 0.123228    # Near the bottom
hole_bot_edge2_dist = 0.06399     # Near the bottom, closer to center than the first bottom hole

# Calculate Z positions for holes (measured from bottom face of the cylinder)
hole_top_z = cyl_height - hole_top_edge_dist
hole_bot1_z = hole_bot_edge1_dist
hole_bot2_z = hole_bot_edge2_dist

# Start with the main cylinder
result = cq.Workplane("XY").circle(cyl_diam/2).extrude(cyl_height)

# For clarity, let's place all holes along the cylinder's X axis (radial direction)
# Holes will go through the cylinder (perpendicular to its axis, along X)
# Center all holes at the cylinder's center (Y=0), but at different Z positions.

# Make the holes
for z in [hole_top_z, hole_bot1_z, hole_bot2_z]:
    result = (
        result.faces('>Z').workplane(origin=(0, 0, z - cyl_height/2))  # shift workplane to appropriate Z
        .hole(hole_diam)
    )

# Rotate the cylinder so it stands along Z (already the case), but can rotate/translate as needed
# For example, rotate 90 deg about X to lay flat along Y, then translate to Z=0
# But since no specific orientation is given, let's apply a rotation (if required)

# Example: rotate 90 deg about X so cylinder is along Y axis
result = result.rotate((0,0,0), (1,0,0), 90)

# Export to STL
result.val().exportStl("CoT_RS.stl")
