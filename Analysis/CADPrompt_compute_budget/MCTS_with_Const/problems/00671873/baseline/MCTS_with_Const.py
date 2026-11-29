import cadquery as cq
# Dimensions
base_length = 0.75
base_height = 0.284211
step_length = 0.347368
step_height = 0.135789
width = 0.658737
# Create 2D side profile with two connected rectangles
profile = (
    cq.Workplane("XZ")
    .moveTo(0, 0)
    .lineTo(base_length, 0)
    .lineTo(base_length, base_height)
    .lineTo(base_length - step_length, base_height)
    .lineTo(base_length - step_length, base_height + step_height)
    .lineTo(0, base_height + step_height)
    .close()
)
# Extrude the profile along the width to form the 3D pedestal
result = profile.extrude(width)
# Export as STL
result.val().exportStl("MCTS_with_Const.stl")