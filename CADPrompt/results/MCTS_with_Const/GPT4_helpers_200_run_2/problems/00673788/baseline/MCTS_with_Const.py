import cadquery as cq
# Step 1: Create a 1.5 x 1.5 square and extrude it
base_length = 1.5
base_width = 1.5
height = 0.09375
wp = cq.Workplane('XY')
solid = wp.rect(base_length, base_width).extrude(height)
# Step 2: Define the triangle to cut
# The bottom-right corner of the square is at (0.75, -0.75)
# Triangle right angle at (0.75, -0.75)
# Leg along X: from (0.75, -0.75) to (0.75-1.125, -0.75)
# Leg along Y: from (0.75, -0.75) to (0.75, -0.75+1.3125)
corner_x = base_length/2
corner_y = -base_width/2
leg_x = 1.125
leg_y = 1.3125
triangle_pts = [
    (corner_x, corner_y),
    (corner_x - leg_x, corner_y),
    (corner_x, corner_y + leg_y)
]
triangle = (
    cq.Workplane('XY')
    .polyline(triangle_pts + [triangle_pts[0]])
    .close()
    .extrude(height + 0.01)
)
# Step 3: Cut triangle from solid
result = solid.cut(triangle)
# Step 4: Export as STL
result.val().exportStl("MCTS_with_Const.stl")