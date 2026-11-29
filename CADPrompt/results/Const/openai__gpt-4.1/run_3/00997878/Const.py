import cadquery as cq

# Step 1: Define main base rectangle
total_length = 0.448905
width = 0.75

# Step 2: Compute height so that width ≈ 2 × height
height = width / 2  # height ≈ 0.375

# Step 3: Hole dimensions and spacing
hole_length = 0.328467
hole_width = 0.229927
spacing_between_inner_edges = 0.104015
hole_corner_radius = 0.02  # Reasonable small radius for rounded corners

# Step 6: Extrusion depth
extrude_depth = 0.136861

# Calculate hole center offset from block center:
holes_center_y = 0  # Centered vertically on the block
# The holes are placed symmetrically about the vertical centerline
total_holes_width = 2 * hole_width + spacing_between_inner_edges
left_hole_x = - (spacing_between_inner_edges + hole_width) / 2
right_hole_x = (spacing_between_inner_edges + hole_width) / 2

# Start building the base block
block = (
    cq.Workplane("XY")
    .rect(total_length, width)
    .extrude(extrude_depth)
)

# Function to sketch one rounded rectangle (hole)
def make_rounded_rect(wp, x, y):
    return (
        wp.center(x, y)
          .rect(hole_length, hole_width)
          .vertices().fillet(hole_corner_radius)
    )

# Sketch both holes on a fresh workplane on the top face
holes_sketch = (
    block
    .faces(">Z").workplane(centerOption="CenterOfMass")
)
holes_sketch = make_rounded_rect(holes_sketch, left_hole_x, holes_center_y)
holes_sketch = make_rounded_rect(holes_sketch, right_hole_x, holes_center_y)

# Now cut both holes at once
block_with_holes = (
    block.cut(
        holes_sketch
        .extrude(-extrude_depth)
    )
)

# Export to STL
block_with_holes.val().exportStl("Const.stl")