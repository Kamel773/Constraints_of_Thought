import cadquery as cq

# Dimensions
length = 0.333015
width = 0.908225
height = 0.006055
cutout_size = 0.090822

# Create the main rectangle
result = cq.Workplane("XY").box(length, width, height)

# Corner positions (relative to center)
x_offset = (length / 2) - (cutout_size / 2)
y_offset = (width / 2) - (cutout_size / 2)

# Define cutout positions (four corners)
cutout_positions = [
    ( x_offset,  y_offset),  # Top right
    (-x_offset,  y_offset),  # Top left
    (-x_offset, -y_offset),  # Bottom left
    ( x_offset, -y_offset)   # Bottom right
]

# Subtract cutouts
for (x, y) in cutout_positions:
    result = result.cut(
        cq.Workplane("XY")
          .transformed(offset=(x, y, 0))
          .box(cutout_size, cutout_size, height, centered=(True, True, False))
    )

# Export as STL
result.val().exportStl("CoT_RS.stl")
