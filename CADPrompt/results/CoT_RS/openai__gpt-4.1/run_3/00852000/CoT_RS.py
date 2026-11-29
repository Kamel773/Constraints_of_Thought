import cadquery as cq

# 1. Create the main square base
length = 0.830095
width = 0.830095
height = 0.1703531

result = cq.Workplane('XY').box(length, width, height)

# 2. Hollow out the inside by cutting a smaller square from the top
inner_length = 0.676879
inner_width = 0.676879
cut_depth = 0.105467

result = result.faces('>Z').workplane().rect(inner_length, inner_width).cutBlind(-cut_depth)

# 3. Create central circle (cylinder) at the bottom center
circle_dia = 0.327945
circle_height = 0.105467

result = result.faces('<Z').workplane().center(0,0).circle(circle_dia/2).extrude(circle_height)

# 4. Create four smaller circles at the corners on top
small_circle_dia = 0.25606
small_circle_height = 0.094448

# Offset from center to place circles near corners
offset = (length/2 - small_circle_dia/2 - 0.05)  # 0.05 units as margin from edge
positions = [
    ( offset,  offset),
    (-offset,  offset),
    (-offset, -offset),
    ( offset, -offset)
]

for (x, y) in positions:
    result = result.faces('>Z').workplane().center(x, y).circle(small_circle_dia/2).extrude(small_circle_height)

# Export the result
result.val().exportStl("CoT_RS.stl")
