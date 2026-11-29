import cadquery as cq

# Parameters
d_cyl = 0.02262  # cylinder diameter
h_cyl = 0.75     # cylinder height
d_hole = 0.015476  # hole diameter
r_cyl = d_cyl / 2

# Edge offsets for holes
edge_offsets = [0.004167, 0.123228, 0.06399]  # distances from the top, bottom, bottom edges respectively

# Main cylinder
cyl = cq.Workplane("XY").circle(r_cyl).extrude(h_cyl)

# Hole positions (all holes go through the full diameter perpendicular to the axis)
# Hole 1: near the top (offset from top edge)
hole1_z = h_cyl - edge_offsets[0]
# Hole 2: near the bottom (offset from bottom edge)
hole2_z = edge_offsets[1]
# Hole 3: also near the bottom, different offset from bottom edge
hole3_z = edge_offsets[2]

# Make holes. For each, position at correct height (z), and through the X axis.
hole_positions = [hole1_z, hole2_z, hole3_z]

result = cyl
for hole_z in hole_positions:
    result = result.faces('>Z').workplane(offset=hole_z - h_cyl).hole(d_hole)

# Rotate and translate for proper orientation if needed
# Example: align cylinder axis along Y and lift base to Z=0
result = result.rotate((0,0,0), (1,0,0), 90).translate((0, h_cyl/2, r_cyl))

# Export
result.val().exportStl("CoT.stl")
