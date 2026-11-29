import cadquery as cq

# Base prism dimensions
length = 0.75
width = 0.28043
height = 0.02045

# Cut-out dimensions
cut_length = 0.318403
cut_width = 0.157741
cut_height = height + 1e-3  # Ensure full cut through

# Cut-out positioning
cut_center_x = 0  # Centered along length
# Centered along width, then offset ABOVE midpoint
cut_center_y = 0.021963
cut_center_z = 0  # Centered in Z direction

# Create base prism
result = cq.Workplane("XY").box(length, width, height)

# Cut the internal rectangle
result = result.cut(
    cq.Workplane("XY")
      .transformed(offset=(cut_center_x, cut_center_y, 0))
      .box(cut_length, cut_width, cut_height)
)

# Rotate the part by -90 degrees around the x-axis
result = result.rotate((0,0,0), (1,0,0), -90)

# Export as STL
result.val().exportStl("MCTS_with_CoT.stl")