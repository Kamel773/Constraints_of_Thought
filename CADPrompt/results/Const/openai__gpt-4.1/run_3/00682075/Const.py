import cadquery as cq

# Step dimensions
base_length = 0.75
step_height = 0.5
step_depth = 0.25

# Step lengths
offset = 0.25
rect2_length = base_length - offset  # 0.5
rect3_length = base_length - 2 * offset  # 0.25

# Construct the step profile as a continuous outline (counterclockwise, outer perimeter):
#   * (0,0): bottom left
#   * (base_length, 0): bottom right
#   * (base_length, step_height): base right up
#   * (rect2_length, step_height): first step-in left
#   * (rect2_length, step_height*2): step1 up
#   * (rect3_length, step_height*2): second step-in left
#   * (rect3_length, step_height*3): step2 up
#   * (0, step_height*3): top left
#   * (0, 0): close
profile_pts = [
    (0, 0),
    (base_length, 0),
    (base_length, step_height),
    (rect2_length, step_height),
    (rect2_length, step_height*2),
    (rect3_length, step_height*2),
    (rect3_length, step_height*3),
    (0, step_height*3),
    (0,0)
]

# Create the workplane and the closed side profile
result = (
    cq.Workplane("XY")
      .polyline(profile_pts)
      .close()
      .extrude(step_depth)
)

# Translate to the specified position
result = result.translate((0.375, -0.25, -0.020659))

# Export to STL
result.val().exportStl("Const.stl")