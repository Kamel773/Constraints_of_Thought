import cadquery as cq

# 1. Create the main square base
length = 0.830095
width = 0.830095
height = 0.1703531
result = cq.Workplane('XY').box(length, width, height)

# 2. Hollow out the inside with a square cut (not through all)
cut_length = 0.676879
cut_width = 0.676879
cut_depth = 0.105467
# The cut starts at the top face and goes down by cut_depth
top_z = height / 2   # Top face Z coordinate
cut_z = top_z - (cut_depth / 2)  # Center of the cut depth
result = result.faces('>Z').workplane(centerOption='CenterOfMass').rect(cut_length, cut_width, centered=True).cutBlind(-cut_depth)

# 3. Add small circle at the bottom center
circle_diameter = 0.327945
circle_height = 0.105467
# Place on the bottom face, centered
result = result.faces('<Z').workplane(centerOption='CenterOfMass').circle(circle_diameter / 2).extrude(circle_height)

# 4. Four small circles at corners on the top face
corner_circle_diameter = 0.25606
corner_circle_height = 0.094448
# Offset from center to locate near corners (inset by margin)
square_half = length / 2
corner_offset = (length - corner_circle_diameter) / 2 * 0.85  # Slightly inset from corner
positions = [
    ( corner_offset,  corner_offset),
    (-corner_offset,  corner_offset),
    (-corner_offset, -corner_offset),
    ( corner_offset, -corner_offset)
]
for (x, y) in positions:
    result = result.faces('>Z').workplane(centerOption='CenterOfMass').pushPoints([(x, y)]).circle(corner_circle_diameter / 2).extrude(corner_circle_height)

# Export as STL
result.val().exportStl("CoT_RS.stl")