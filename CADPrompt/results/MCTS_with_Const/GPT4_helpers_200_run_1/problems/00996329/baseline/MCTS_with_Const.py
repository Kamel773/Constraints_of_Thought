import cadquery as cq

# Dimensions
width = 0.333333
length = 0.666667
thickness = 0.083333  # This is the extrusion (height) of the bracket
leg_width = thickness  # The 'L' legs have thickness equal to the bracket thickness

# Draw the L-shaped profile on the XY plane
# Start at (0,0), draw along X (length), up leg thickness, left to make the horizontal leg, up to width, right to complete vertical leg, then down and back to close
points = [
    (0, 0),
    (length, 0),
    (length, leg_width),
    (leg_width, leg_width),
    (leg_width, width),
    (0, width),
    (0, 0)
]

result = cq.Workplane("XY").polyline(points).close().extrude(thickness)

result.val().exportStl("MCTS_with_Const.stl")