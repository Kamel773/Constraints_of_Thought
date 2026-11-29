import cadquery as cq

# Parameters
circle_diameter = 0.358436
rect_length = 0.192347
rect_width = 0.592709
rect_height = rect_width * 7  # 7 times the width
rect_overlap = 0.02193
hole_diameter = 0.052367
hole_edge_dist = 0.048552
extrude_depth = 0.029536

# Start a workplane
result = cq.Workplane("XY")

# Draw the thermometer bulb (circle)
result = result.circle(circle_diameter / 2)

# Rectangle position:
# - Place rectangle so its bottom edge overlaps the circle by rect_overlap units
# - The left edge of the rectangle aligns with the rightmost point of the circle
#   (circle at (0,0), so place rectangle centered horizontally)
# Rectangle bottom y = circle_top_y - rect_overlap
circle_top_y = circle_diameter / 2
rect_bottom_y = circle_top_y - rect_overlap
rect_center_y = rect_bottom_y + rect_height / 2

# Rectangle is vertically above the circle, center x=0
def rectangle():
    return cq.Sketch().rect(rect_width, rect_height).moved(cq.Location(cq.Vector(0, rect_center_y, 0)))

# Main sketch: combine circle and rectangle
thermo_sketch = (
    cq.Sketch().circle(circle_diameter / 2)
    + rectangle()
)

# Cut the hole near the rectangle's top edge
# Hole center y: rectangle top edge - hole_edge_dist - hole_radius
rect_top_y = rect_bottom_y + rect_height
hole_center_y = rect_top_y - hole_edge_dist - hole_diameter / 2
hole_center = (0, hole_center_y)

thermo_sketch = (
    thermo_sketch
    - cq.Sketch().circle(hole_diameter / 2).moved(cq.Location(cq.Vector(*hole_center, 0)))
)

# Extrude
result = (
    cq.Workplane("XY")
    .placeSketch(thermo_sketch)
    .extrude(extrude_depth)
)

# Export
result.val().exportStl("CoT.stl")