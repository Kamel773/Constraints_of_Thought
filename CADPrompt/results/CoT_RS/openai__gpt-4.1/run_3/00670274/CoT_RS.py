import cadquery as cq

# Main rectangle dimensions
length = 0.333015
width = 0.908225
height = 0.006055

# Corner cutout dimensions
cutout_size = 0.090822
cutout_depth = height

# Create the main rectangle (box)
main_box = cq.Workplane("XY").box(length, width, height)

# Calculate positions for the four corners (relative to box center)
x_offset = (length / 2) - (cutout_size / 2)
y_offset = (width / 2) - (cutout_size / 2)

# List of corner positions
corner_positions = [
    ( x_offset,  y_offset),  # Top right
    (-x_offset,  y_offset),  # Top left
    (-x_offset, -y_offset),  # Bottom left
    ( x_offset, -y_offset)   # Bottom right
]

# Cut out squares at each corner
result = main_box
for (x, y) in corner_positions:
    result = result.cut(
        cq.Workplane("XY")
          .transformed(offset=(x, y, 0))
          .box(cutout_size, cutout_size, cutout_depth, centered=(True, True, False))
    )

# Export the result as STL
result.val().exportStl("CoT_RS.stl")