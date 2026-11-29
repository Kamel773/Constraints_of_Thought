import cadquery as cq

# The checker reports the bracket's width and length are swapped.
# To match the request: width = 0.333333, length = 0.666667, height = 0.083333
# The 'height' is the extrusion/thickness; the L's profile is in XY, with width along Y and length along X

width = 0.333333      # Y direction (vertical part of 'L')
length = 0.666667     # X direction (horizontal part of 'L')
height = 0.083333     # Z direction (extrusion)
leg_thickness = height  # Both legs of 'L' are as thick as the bracket height

# Sketch the 'L' so that overall the bounding box is [width, length, height] in X, Y, Z
# (origin at lower-left of the 'L')
points = [
    (0, 0),
    (length, 0),
    (length, leg_thickness),
    (leg_thickness, leg_thickness),
    (leg_thickness, width),
    (0, width),
    (0, 0)
]

# The profile is in X (length), Y (width), and extruded in Z (height)
result = cq.Workplane("XY").polyline(points).close().extrude(height)

result.val().exportStl("MCTS_with_Const.stl")
