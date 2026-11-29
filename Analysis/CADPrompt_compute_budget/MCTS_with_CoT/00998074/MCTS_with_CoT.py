import cadquery as cq

# Parameters
bulb_dia = 0.358436
stem_length = 0.192347
stem_width = 0.592709
stem_height = stem_width * 7  # According to description
circle_overlap = 0.02193
hole_dia = 0.052367
hole_dist_from_top = 0.048552
extrude_depth = 0.029536

# Start workplane
wp = cq.Workplane('XY')

# 1. Draw the bulb (main circle)
bulb = wp.circle(bulb_dia / 2)

# 2. Position and draw the stem (rectangle)
# Rectangle bottom must overlap the bulb by 0.02193 units
# Place rectangle with its center calculated accordingly
# Rectangle is vertical: width along X, height along Y
# The bottom of rectangle is at Y = (bulb_dia / 2) - circle_overlap
rect_center_y = (bulb_dia / 2) - circle_overlap + stem_height / 2
bulb_and_stem = bulb.moveTo(0, rect_center_y).rect(stem_width, stem_height, centered=True)

# 3. Draw the hole near the top edge of the rectangle
# The center of the hole is at Y = rectangle_top - hole_dist_from_top
rect_top_y = rect_center_y + (stem_height / 2)
hole_center_y = rect_top_y - hole_dist_from_top
bulb_stem_with_hole = bulb_and_stem.moveTo(0, hole_center_y).circle(hole_dia / 2)

# 4. Make a closed profile and extrude
# The first two profiles are additive, the last (hole) is subtractive
solid = bulb_stem_with_hole.extrude(extrude_depth)

# Cut the hole through the solid
solid = solid.faces('>Z').workplane(centerOption="CenterOfMass").center(0, hole_center_y).hole(hole_dia)

# Export
solid.val().exportStl("MCTS_with_CoT.stl")