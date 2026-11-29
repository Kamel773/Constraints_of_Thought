import cadquery as cq

# Dimensions
width = 0.333333
height = 0.083333
bracket_total_height = 0.75
length = bracket_total_height - height  # 0.666667
thickness = 0.083333  # Bracket extrusion thickness

# L-shape profile points (starting from the bottom left corner, counterclockwise)
l_profile = [
    (0, 0),
    (0, width),
    (height, width),
    (height, height),
    (length, height),
    (length, 0)
]

# Create 2D L-profile and extrude
result = (
    cq.Workplane("XY")
    .polyline(l_profile)
    .close()
    .extrude(thickness)
)

result.val().exportStl("MCTS_with_Const.stl")