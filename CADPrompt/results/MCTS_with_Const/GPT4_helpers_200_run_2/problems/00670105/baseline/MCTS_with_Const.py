import cadquery as cq
# Dimensions
rect_width = 0.477273
rect_height = 0.2727275
tri_base = 0.204545
prism_width = 0.75
# Construct pentagonal profile
wp = cq.Workplane('XY')
half_rect_width = rect_width / 2
half_tri_base = tri_base / 2
# Points for the pentagonal profile
pts = [
    (-half_rect_width, 0),  # Lower left
    (half_rect_width, 0),   # Lower right
    (half_rect_width, rect_height),  # Upper right rectangle
    (half_tri_base, rect_height),    # Right base of triangle
    (0, rect_height + (tri_base / 2)), # Apex of triangle (isosceles, vertical above center)
    (-half_tri_base, rect_height),   # Left base of triangle
    (-half_rect_width, rect_height)  # Upper left rectangle
]
# Build and extrude
result = wp.polyline(pts).close().extrude(prism_width)
result.val().exportStl("MCTS_with_Const.stl")