import cadquery as cq
# This code corrects the previous errors:
# - Extrusion is now by 0.25 units (depth of pedestal)
# - The stepped profile is drawn as a 2D side profile (XZ-plane), with Y as the extrude direction (width)
# - Each step is sized as specified: base 0.75, second 0.5, third 0.25 in length, all 0.25 in height
# - Width of pedestal is 0.5 units (extrude distance)
# - Final translation as specified

# Step dimensions
base_length = 0.75
middle_length = 0.75 - 0.25  # 0.5
upper_length = 0.75 - 0.25*2 # 0.25
step_height = 0.25
width = 0.5  # Y axis (extrude direction)

# Points for side profile (XZ plane, Y=0)
# Origin at (0,0); 0,0 is bottom-left of base rectangle
pts = [
    (0, 0),                              # bottom-left of base
    (base_length, 0),                     # bottom-right of base
    (base_length, step_height),           # top-right of base
    (middle_length, step_height),         # bottom-right of 2nd step
    (middle_length, step_height*2),       # top-right of 2nd step
    (upper_length, step_height*2),        # bottom-right of 3rd step
    (upper_length, step_height*3),        # top-right of 3rd step
    (0, step_height*3),                   # top-left overall
    (0, 0)                                # close
]

# Create profile in XZ plane, extrude along Y
profile = cq.Workplane('XZ').polyline(pts).close()
result = profile.extrude(width)

# Move to specified location
result = result.translate((0.375, -0.25, -0.020659))

# Export as STL
result.val().exportStl('MCTS_with_Const.stl')
