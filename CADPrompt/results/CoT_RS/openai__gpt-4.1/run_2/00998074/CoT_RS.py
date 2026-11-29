import cadquery as cq

# Parameters
d_circle = 0.358436
rect_length = 0.192347
rect_width = 0.592709
rect_height = rect_width * 7  # 4.148963
rect_overlap = 0.02193
hole_d = 0.052367
hole_edge_dist = 0.048552
extrude_depth = 0.029536

# 1. Draw the main circle (thermometer bulb) on XY Workplane and extrude to get a solid
result = cq.Workplane("XY").circle(d_circle / 2).extrude(extrude_depth)

# 2. Compute rectangle center y coordinate
y_rect_c = (d_circle / 2) - rect_overlap + (rect_height / 2)

# 3. Create rectangle as a box, extruded, positioned at the calculated y coordinate
rect = (
    cq.Workplane("XY")
    .moveTo(0, y_rect_c)
    .rect(rect_length, rect_height, centered=True)
    .extrude(extrude_depth)
)

# 4. Union rectangle to the main bulb
thermo = result.union(rect)

# 5. Cut the small circular hole near the top edge of the rectangle
# The top of the rectangle = y_rect_c + rect_height/2
# The hole center = top of rect - hole_edge_dist - hole_d/2
y_hole_c = y_rect_c + (rect_height / 2) - hole_edge_dist - (hole_d / 2)

hole = (
    cq.Workplane("XY")
    .moveTo(0, y_hole_c)
    .circle(hole_d / 2)
    .extrude(extrude_depth + 0.001)  # Slightly more to guarantee through-hole
)

thermo = thermo.cut(hole)

# 6. Export the result
thermo.val().exportStl("CoT_RS.stl")
