import cadquery as cq

# Base dimensions
base_length = 0.5
base_width = 0.75
base_height = 0.15

top_length = 0.5
# reduced width for tier
top_width = 0.35
top_height = 0.15

hole_diameter = 0.2

# Compute the Y position for the center of the top rectangle
# The base goes from -base_width/2 to +base_width/2 in Y.
# The top block should be positioned so its bottom edge aligns with the base's +Y edge.
# Thus, center Y of top = (base_width/2) - (top_width/2)
y_top_center = (base_width / 2) - (top_width / 2)

# Create the base block
result = (
    cq.Workplane("XY")
    .rect(base_length, base_width)
    .extrude(base_height)
)

# Add the top tier
top_tier = (
    cq.Workplane("XY")
    .center(0, y_top_center)
    .rect(top_length, top_width)
    .extrude(top_height)
)

# Combine the base and top tier
result = result.union(top_tier)

# Hole passes through both tiers, centered in the upper block
hole_depth = base_height + top_height

# Place hole at correct Y position (centered in top tier)
result = (
    result
    .faces("+Z")
    .workplane(centerOption='CenterOfMass')  # place on very top face
    .center(0, y_top_center)
    .hole(hole_diameter, depth=hole_depth, clean=True)
)

# Now, reposition the model so its geometric center is at the origin
# Calculate the bounding box of the object
bb = result.val().BoundingBox()
x_c = (bb.xmin + bb.xmax) / 2
y_c = (bb.ymin + bb.ymax) / 2
z_c = (bb.zmin + bb.zmax) / 2

result = result.translate((-x_c, -y_c, -z_c))

# Export as STL
result.val().exportStl("MCTS.stl")