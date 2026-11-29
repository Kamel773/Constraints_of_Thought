import cadquery as cq

# Dimensions
cyl_diam = 0.02262
cyl_height = 0.75
hole_diam = 0.015476

# Distances from edges
hole1_dist_top = 0.004167      # from top
hole2_dist_bottom = 0.123228   # from bottom
hole3_dist_bottom = 0.06399    # from bottom (closer to center)

# Build the main cylinder centered at (0,0,0)
result = cq.Workplane("XY").circle(cyl_diam/2).extrude(cyl_height)

# Calculate Z heights for holes
z_top_edge = cyl_height/2
z_bottom_edge = -cyl_height/2

z_hole1 = z_top_edge - hole1_dist_top
z_hole2 = z_bottom_edge + hole2_dist_bottom
z_hole3 = z_bottom_edge + hole3_dist_bottom

# Hole positions: all holes go through the cylinder along X axis
# Place hole1 (top)
result = result.faces(">Z").workplane(centerOption="CenterOfMass").transformed(offset=(0,0,z_hole1 - z_top_edge)).hole(hole_diam)
# Place hole2 (bottom, farther from center)
result = result.faces(">Z").workplane(centerOption="CenterOfMass").transformed(offset=(0,0,z_hole2 - z_top_edge)).hole(hole_diam)
# Place hole3 (bottom, closer to center)
result = result.faces(">Z").workplane(centerOption="CenterOfMass").transformed(offset=(0,0,z_hole3 - z_top_edge)).hole(hole_diam)

# Optional: Rotate and translate the final assembly for proper orientation
# For example: rotate so cylinder is along X axis, and center at origin
result = result.rotate((0,0,0), (0,1,0), 90)

result.val().exportStl("MCTS_with_CoT.stl")