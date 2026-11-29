import cadquery as cq
# Dimensions
base_length = 0.75
step_height = 0.25
step_width = 0.5
step_reduction = 0.25
extrude_depth = 0.25
# Calculate rectangles' lengths
length1 = base_length
length2 = base_length - step_reduction
length3 = base_length - 2 * step_reduction
# Define points for side profile (start at bottom left, go clockwise)
pts = [
    (0, 0),
    (length1, 0),
    (length1, step_height),
    (length2, step_height),
    (length2, 2 * step_height),
    (length3, 2 * step_height),
    (length3, 3 * step_height),
    (0, 3 * step_height),
    (0, 0)
]
# Create closed profile
profile = cq.Workplane("XY").polyline(pts).close()
# Extrude to solid
result = profile.extrude(step_width)
# Translate to required position
result = result.translate((0.375, -0.25, -0.020659))
# Export
result.val().exportStl("MCTS_with_Const.stl")