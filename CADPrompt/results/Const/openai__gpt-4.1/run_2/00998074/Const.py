import cadquery as cq

# Parameters
circle_diameter = 0.358436
stem_width = 0.592709
stem_length = 0.192347
stem_height = 7 * stem_width  # 4.148963
stem_overlap = 0.02193
hole_diameter = 0.052367
hole_offset_top = 0.048552
extrude_depth = 0.029536

# Derived values
circle_radius = circle_diameter / 2
stem_half_width = stem_width / 2
stem_bottom_to_circle_top = stem_overlap

# Place the base circle at (0,0)
# The stem (rectangle) is centered in X, and its bottom edge overlaps the circle at the topmost point (y=+r)
# The stem's bottom edge is at y = circle_radius - stem_overlap
# The stem's top edge is at y = circle_radius - stem_overlap + stem_height

stem_bottom_y = circle_radius - stem_overlap
stem_top_y = stem_bottom_y + stem_height

# The hole is centered horizontally, and offset from the stem's top edge
hole_center_y = stem_top_y - hole_offset_top

# Create the 2D sketch
sketch = (
    cq.Workplane("XY")
    # Draw the bulb (circle)
    .circle(circle_radius)
    # Draw the stem (rectangle)
    .rect(stem_width, stem_height)
    .translate((0, stem_bottom_y + stem_height / 2))
)

# Union the two shapes
# CadQuery doesn't provide direct 2D union of sketches, so we use combine=True in extrude

# Now, cut the hole from the stem area
thermo = (
    cq.Workplane("XY")
    # Bulb (circle)
    .circle(circle_radius)
    .extrude(extrude_depth)
    # Stem (rectangle)
    .faces("<Z").workplane()
    .center(0, stem_bottom_y + stem_height / 2)
    .rect(stem_width, stem_height)
    .extrude(extrude_depth)
    # Cut the hole near the top of the stem
    .faces("<Z").workplane()
    .center(0, hole_center_y)
    .hole(hole_diameter, extrude_depth)
)

thermo.val().exportStl("Const.stl")