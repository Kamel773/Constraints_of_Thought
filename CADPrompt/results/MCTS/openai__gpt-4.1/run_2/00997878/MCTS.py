import cadquery as cq

# Parameters
block_length = 0.448905  # along X
block_width = 0.75       # along Y
block_height = 0.136861  # extrude depth

hole_length = 0.328467   # along X
hole_width = 0.229927    # along Y
hole_spacing = 0.104015  # space between holes (along Y)

hole_corner_radius = min(hole_length, hole_width) * 0.12  # Reasonable corner radius

# Calculate positions for the holes
hole_centers_y = [
    (hole_spacing + hole_width)/2,   # Positive Y hole
    -(hole_spacing + hole_width)/2   # Negative Y hole
]

# Build base solid
result = (
    cq.Workplane("XY")
    .box(block_length, block_width, block_height)
)

# Cut out holes as rectangles first
result = (
    result
    .faces('>Z')
    .workplane()
    .pushPoints([(0, y) for y in hole_centers_y])
    .rect(hole_length, hole_width)
    .cutBlind(-block_height - 0.01)
)

# Now fillet the inner vertical edges of the holes if needed
if hole_corner_radius > 0:
    # The vertical hole edges are parallel to Z and inside the cut holes, so we can filter by direction and position
    # Select vertical edges that are inside (not on the external block perimeter)
    inner_edges = result.edges("|Z and <Y and >Y and <X and >X")
    # If no inner edges are found (inner_edges.size() == 0), we skip fillet
    if inner_edges.size() > 0:
        result = inner_edges.fillet(hole_corner_radius)

# Export to STL
result.val().exportStl("MCTS.stl")