import cadquery as cq
# Step dimensions
base_length = 0.75
step_height = 0.5
step_depth = 0.25
extrude_depth = 0.25
# Define the side profile points for the three stacked rectangles
# Starting from bottom left, moving counterclockwise
pts = [
    (0, 0),
    (base_length, 0),
    (base_length, step_height),
    (base_length - step_depth, step_height),
    (base_length - step_depth, step_height*2),
    (base_length - step_depth*2, step_height*2),
    (base_length - step_depth*2, step_height*3),
    (0, step_height*3),
    (0, 0)
]
# Create the closed profile and extrude
result = (
    cq.Workplane("XY")
    .polyline(pts)
    .close()
    .extrude(extrude_depth)
)
# Move to requested position
result = result.translate((0.375, -0.25, -0.020659))
result.val().exportStl("MCTS_with_Const.stl")