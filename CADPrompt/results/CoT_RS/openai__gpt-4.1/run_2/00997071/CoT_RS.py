import cadquery as cq

# Main rectangle dimensions
main_length = 0.636792
main_width = 0.56638
main_height = 0.099057

# Tab rectangle dimensions
extra = 0.113207 * 2

tab_length = main_length + extra  # 0.636792 + 0.226414 = 0.863206
tab_width = 0.141509
tab_offset = (main_width / 2) + (tab_width / 2)  # Offset from center to place tabs

# Create main rectangle and extrude first
def make_rect(l, w, z=main_height, offset_y=0):
    return cq.Workplane("XY").rect(l, w).translate((0, offset_y)).extrude(z)

# Extrude main body
main_body = make_rect(main_length, main_width)

# Extrude tabs (top and bottom)
tab_top = make_rect(tab_length, tab_width, offset_y=tab_offset)
tab_bottom = make_rect(tab_length, tab_width, offset_y=-tab_offset)

# Union all solids
result = main_body.union(tab_top).union(tab_bottom)

# Cut central hole
result = result.faces('>Z').workplane(centerOption='CenterOfMass').hole(0.318396)

# Export as STL
result.val().exportStl("CoT_RS.stl")
