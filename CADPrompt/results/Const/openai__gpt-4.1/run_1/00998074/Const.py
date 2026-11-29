import cadquery as cq

# Parameters
circle_diameter = 0.358436
stem_width = 0.592709
stem_length = 0.192347
stem_height = stem_width * 7  # 4.148963
stem_overlap = 0.02193
extrude_depth = 0.029536
hole_diameter = 0.052367
hole_offset_from_top = 0.048552

# Reference centers (all sketches in the XY plane)
circle_radius = circle_diameter / 2
stem_half_width = stem_width / 2

# The bottom of the stem overlaps the circle by 0.02193 units
# Place the circle center at (0, 0)
# The stem is vertically oriented (height in Y direction)

# Calculate stem bottom Y position
stem_bottom_y = circle_radius - stem_overlap
stem_top_y = stem_bottom_y + stem_height

# The rectangle (stem) center is at Y = stem_bottom_y + stem_height/2
stem_center_y = stem_bottom_y + stem_height / 2

# Hole is horizontally aligned to stem center (X=0), and is hole_offset_from_top below stem top
top_edge_y = stem_top_y
hole_center_y = top_edge_y - hole_offset_from_top
hole_center = (0, hole_center_y)

# Start sketching
result = (
    cq.Workplane("XY")
    # Draw the bulb circle at (0, 0)
    .circle(circle_radius)
    # Draw the stem rectangle (centered at (0, stem_center_y))
    .rect(stem_width, stem_height, centered=True)
    .translate((0, stem_center_y, 0))
    # Union the shapes by using .union, or better: Do separate extrudes and union
)

# Now, extrude the 2D sketch FIRST, THEN cut the hole!
solid = result.extrude(extrude_depth)

# Cut the hole near the top edge, at (0, hole_center_y)
hole_pos = (0, hole_center_y, extrude_depth/2)
solid = solid.faces('>Z').workplane(centerOption="CenterOfMass") \
            .pushPoints([(hole_center[0], hole_center[1])]) \
            .hole(hole_diameter)

# Export the result
solid.val().exportStl("Const.stl")