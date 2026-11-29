import cadquery as cq

# 1. Create the base square and extrude
base_length = 0.830095
base_height = 0.1703531
result = cq.Workplane('XY').box(base_length, base_length, base_height)

# 2. Hollow out the inside by cutting a smaller square from the top, but not all the way through
inner_length = 0.676879
hollow_depth = 0.105467
result = result.faces('>Z').workplane(centerOption='CenterOfMass').rect(inner_length, inner_length).cutBlind(-hollow_depth)

# 3. Create centered bottom circle and extrude up
center_circle_dia = 0.327945
center_circle_height = 0.105467
center_circle = cq.Workplane('XY').circle(center_circle_dia/2).extrude(center_circle_height)

result = result.union(center_circle)

# 4. Create four small circles on top, near corners, extruded up from the top face
small_circle_dia = 0.25606
small_circle_height = 0.094448
# Offset from center to find positions (distance from the square center to the circle center)
corner_offset = (base_length/2 - small_circle_dia/2 - 0.05)  # 0.05 added as a safety margin

# Positions: (+x, +y), (+x, -y), (-x, +y), (-x, -y)
circle_positions = [
    ( corner_offset,  corner_offset),
    ( corner_offset, -corner_offset),
    (-corner_offset,  corner_offset),
    (-corner_offset, -corner_offset)
]

# Place the circles on top face
for (x, y) in circle_positions:
    circle = (
        cq.Workplane('XY')
        .center(x, y)
        .workplane(offset=base_height/2)
        .circle(small_circle_dia/2)
        .extrude(small_circle_height)
    )
    result = result.union(circle)

# Export the result
result.val().exportStl("CoT.stl")
