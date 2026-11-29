import cadquery as cq

# Rectangle parameters
rect_width = 0.399631
rect_height = 0.091591

# Semi-hexagonal section parameters
semi_hex_length = (2/3) * rect_width  # 2/3 of rectangle's width
semi_hex_max_width = 0.188808

# Extrude height
extrude_height = 0.133054

# Build the profile in the XY plane, starting at (0, 0) lower left
# Rectangle corners
rect_ll = (0, 0)
rect_lr = (rect_width, 0)
rect_ur = (rect_width, rect_height)
rect_ul = (0, rect_height)

# Semi-hexagon base runs from rect_ll to (semi_hex_length, 0)
semi_hex_base_end = (semi_hex_length, 0)

# Semi-hexagon points (flat side up, protruding down from rectangle)
# Three points below the base: at 1/6, 1/2, and 5/6 of semi_hex_length
pL = (semi_hex_length/6, -semi_hex_max_width)
pM = (semi_hex_length/2, -semi_hex_max_width)
pR = (5*semi_hex_length/6, -semi_hex_max_width)

# Define the profile, CCW starting at (0,0):
#   1. Along rectangle bottom to end of semi-hex
#   2. Down to right outer vert (pR)
#   3. To apex (pM)
#   4. To left outer vert (pL)
#   5. Back to start of base
#   6. Up left edge, over top, down right edge
profile = [
    rect_ll,                      # 1. start lower-left
    semi_hex_base_end,            # 2. along bottom (right, to end of semi-hex)
    pR,                          # 3. down to right outer vertex
    pM,                          # 4. to middle apex
    pL,                          # 5. to left outer vertex
    rect_ll,                     # 6. back to lower-left
    rect_ul,                     # 7. up left edge
    rect_ur,                     # 8. over top
    rect_lr,                     # 9. down right edge
    rect_ll                      # 10. close profile
]

result = cq.Workplane("XY").polyline(profile).close().extrude(extrude_height)

result.val().exportStl("MCTS_with_Const.stl")
