import cadquery as cq

# Dimensions
base_width = 0.440093
base_length = 0.143395  # Height in description is the shorter side (base 'length')
base_thickness = 0.143395
wall_outer_width = base_width
wall_outer_length = base_length
wall_inner_width = 0.382387
wall_inner_length = 0.143395  # Ensured inner fits inside outer
wall_height = 0.131228
chamfer_radius = 0.017381

# Create the base
result = (
    cq.Workplane("XY")
    .rect(base_width, base_length)
    .extrude(base_thickness)
)

# Create the walls on top of the base
walls = (
    cq.Workplane("XY")
    .workplane(offset=base_thickness)
    .rect(wall_outer_width, wall_outer_length)
    .rect(wall_inner_width, wall_inner_length)
    .extrude(wall_height)
)

# Combine base and walls
box = result.union(walls)

# Add chamfer to inside vertical edges of the wall
# We need to properly select vertical edges on the inner cutout. These are the Z-parallel edges on the inner loop above the base.
# We'll select using a chained selector:
# 1. '>Z' (vertical in +Z or -Z) and
# 2. '<(wall_inner_width / 2)' and '<(wall_inner_length / 2)' for X and Y, to focus inside.
# The simplest robust selector: select all vertical (-Z) edges on the inner wall above the base (i.e., Z spans from base_thickness to base_thickness+wall_height and are not the outermost edges)
# In CadQuery, to select the inside vertical edges, we often use ".edges('>Z and <(X or Y or both)')" but strictly, we can use geometry.

# We'll use >Z to get all vertical edges pointing in +Z (all vertical edges), then filter those inside the part:
inner_edges = box.edges('>Z').filter(
    lambda e: (
        # The edge is near the inner rectangle: both X and Y are at the inner offset
        min(abs(v.toTuple()[0]) for v in e.Vertices()) > (wall_inner_width / 2 - 1e-5) - 1e-5 or
        min(abs(v.toTuple()[1]) for v in e.Vertices()) > (wall_inner_length / 2 - 1e-5) - 1e-5
    )
)
box = inner_edges.chamfer(chamfer_radius)

# Final translation
target_x = (wall_outer_length / 2) - 0.030417
# Use wall_outer_width for y, since the width is the longer side
target_y = (wall_outer_width / 2) - 0.030417 + 0.001564
target_z = (base_thickness + wall_height) / 2
box = box.translate((target_x, target_y, target_z))

# Save the result as STL
box.val().exportStl("CoT.stl")
