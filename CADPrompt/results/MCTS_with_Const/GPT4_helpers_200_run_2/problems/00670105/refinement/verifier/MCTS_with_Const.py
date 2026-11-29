import cadquery as cq
# Based on request: lower part is a rectangle, upper part is a triangle
rect_width = 0.477273
rect_height = 0.2727275
tri_base = 0.204545
prism_width = 0.75
# Calculate coordinates
half_rect_width = rect_width / 2
half_tri_base = tri_base / 2
# Rectangle: bottom left, bottom right, upper right, upper left
# Triangle: left base, right base (on top rectangle), apex (centered above)
# Start at lower left corner, go CCW
pts = [
    (-half_rect_width, 0),  # 0: Rectangle bottom left
    (half_rect_width, 0),   # 1: Rectangle bottom right
    (half_rect_width, rect_height),  # 2: Rectangle upper right
    (half_tri_base, rect_height),    # 3: Triangle base right (on top of rectangle)
    (0, rect_height + (tri_base / 2)), # 4: Triangle apex (isosceles: height = tri_base/2)
    (-half_tri_base, rect_height),   # 5: Triangle base left (on top of rectangle)
    (-half_rect_width, rect_height)  # 6: Rectangle upper left
]
# Build the 2D profile and extrude
result = cq.Workplane('XY').polyline(pts).close().extrude(prism_width)
result.val().exportStl("MCTS_with_Const.stl")
