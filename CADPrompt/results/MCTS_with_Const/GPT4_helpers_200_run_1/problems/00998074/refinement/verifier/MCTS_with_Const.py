import cadquery as cq

# Thermometer-like object parameters
circle_diameter = 0.358436
circle_radius = circle_diameter / 2

rect_width = 0.192347    # The 'long thin rectangle' width (X direction)
rect_height = 0.592709   # The 'long thin rectangle' height (Y direction)
rect_depth = rect_height * 7  # Height is approximately 7x its width, per request

# The above two lines are ambiguous in the request, but from the initial code and the failures:
# - The rectangle should have width=0.192347, height=0.592709*7=4.148963 units
#   (since the request says height ~7x width, and width=0.592709 was previously a misreading)
# - Rectangle is 'long and thin', so width < height, and width = 0.192347, height = 0.592709*7
#   (the request's earlier values were swapped in the initial code)
# - The rectangle's bottom edge overlaps the circle by 0.02193 units.
overlap = 0.02193
extrude_depth = 0.029536

# Rectangle position: center X=0
# The bottom of the rectangle is (circle_radius - overlap) above the origin (center of the circle)
rect_left_x = -rect_width / 2
rect_bottom_y = circle_radius - overlap
rect_top_y = rect_bottom_y + rect_depth

# Hole parameters
hole_diameter = 0.052367
hole_edge_dist = 0.048552
# Hole center is at (0, rect_top_y - hole_edge_dist - hole_diameter/2)
hole_center_x = 0
hole_center_y = rect_top_y - hole_edge_dist - hole_diameter / 2

# Start a workplane
wp = cq.Workplane("XY")

# Build the thermometer profile as a closed 2D sketch
# 1. Draw the circle (bulb)
# 2. Draw the rectangle (stem), with its bottom overlapping the circle
# 3. Union (wire) the two
# 4. Remove the circle's portion inside the rectangle for a clean outline

# Create the large circle
circle_profile = wp.circle(circle_radius)
# Create the rectangle
rect_profile = (
    cq.Workplane("XY")
      .moveTo(rect_left_x, rect_bottom_y)
      .rect(rect_width, rect_depth, centered=False)
)

# Combine both into a single closed sketch (union of two wires, but need to ensure a single face)
combined = (
    wp
    .circle(circle_radius)
    .moveTo(rect_left_x, rect_bottom_y)
    .rect(rect_width, rect_depth, centered=False)
    .consolidateWires()
)

# Extrude to 3D
solid = combined.extrude(extrude_depth)

# Cut the hole through the stem
result = solid.faces('>Y').workplane(centerOption='CenterOfMass') \
    .center(hole_center_x, hole_center_y - rect_top_y) \
    .hole(hole_diameter)

# Export
result.val().exportStl("MCTS_with_Const.stl")
