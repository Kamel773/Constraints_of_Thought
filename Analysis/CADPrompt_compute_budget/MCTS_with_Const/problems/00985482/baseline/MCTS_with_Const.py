import cadquery as cq

# Dimensions
length = 0.75
width = 0.340821
height = 0.031444
right_margin = 0.16366
left_margin = 0.117823
hole_offset = 0.047166

# Outer Trapezoid Points (centered at origin for convenience)
# Along X: leftmost at -length/2, rightmost at +length/2
# Along Y: bottom at -width/2, top at +width/2
x_left_bottom = -length / 2 + left_margin
x_right_bottom = length / 2 - right_margin
x_left_top = -length / 2
x_right_top = length / 2

y_bottom = -width / 2

y_top = width / 2
outer_pts = [
    (x_left_bottom, y_bottom),         # left-bottom
    (x_right_bottom, y_bottom),        # right-bottom
    (x_right_top, y_top),              # right-top
    (x_left_top, y_top)                # left-top
]

# Inner Trapezoid (hole) is offset inwards by hole_offset from each edge
x_left_bottom_hole = x_left_bottom + hole_offset
x_right_bottom_hole = x_right_bottom - hole_offset
x_left_top_hole = x_left_top + hole_offset
x_right_top_hole = x_right_top - hole_offset
y_bottom_hole = y_bottom + hole_offset
y_top_hole = y_top - hole_offset
inner_pts = [
    (x_left_bottom_hole, y_bottom_hole),
    (x_right_bottom_hole, y_bottom_hole),
    (x_right_top_hole, y_top_hole),
    (x_left_top_hole, y_top_hole)
]

# Create the base solid
result = (
    cq.Workplane("XY")
    .polyline(outer_pts).close()
    .extrude(height)
)

# Cut the trapezoidal hole
result = (
    result.faces("<Z").workplane()
    .polyline(inner_pts).close()
    .cutBlind(-height)
)

# Export as STL
result.val().exportStl("MCTS_with_Const.stl")
