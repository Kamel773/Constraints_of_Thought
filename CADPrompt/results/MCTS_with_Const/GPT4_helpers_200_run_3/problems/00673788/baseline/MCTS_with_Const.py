import cadquery as cq
# Square base dimensions
square_size = 1.5
thickness = 0.09375
# Triangle legs
tri_leg_x = 1.125
tri_leg_y = 1.3125
# Build square base
result = cq.Workplane("XY").rect(square_size, square_size).extrude(thickness)
# Define triangle vertices (bottom-right corner at (0,0))
# Place square with bottom-left at (0,0), extrude up
# Bottom-right corner: (square_size, 0)
tri_pts = [
    (square_size, 0),  # Bottom-right corner
    (square_size - tri_leg_x, 0),  # Along bottom edge leftwards
    (square_size, tri_leg_y)  # Up along right edge
]
# Cut triangle from the base
result = result.cut(
    cq.Workplane("XY")
    .polyline(tri_pts)
    .close()
    .extrude(thickness + 1e-3)
)
result.val().exportStl("MCTS_with_Const.stl")