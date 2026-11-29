import cadquery as cq

# Dimensions
length = 0.333015
width = 0.908225
height = 0.006055
cutout_size = 0.090822

# Create main rectangle
main_body = cq.Workplane('XY').box(length, width, height)

# Positions for cutouts (corners)
offset_x = (length / 2) - (cutout_size / 2)
offset_y = (width / 2) - (cutout_size / 2)
corner_positions = [
    ( offset_x,  offset_y),  # Top right
    (-offset_x,  offset_y),  # Top left
    (-offset_x, -offset_y),  # Bottom left
    ( offset_x, -offset_y),  # Bottom right
]

# Create cutouts at corners
result = main_body
for x, y in corner_positions:
    result = result.faces('>Z').workplane(centerOption='CenterOfMass').transformed(offset=(x, y, 0)).rect(cutout_size, cutout_size).cutBlind(-height)

# Export to STL
result.val().exportStl("ToT.stl")