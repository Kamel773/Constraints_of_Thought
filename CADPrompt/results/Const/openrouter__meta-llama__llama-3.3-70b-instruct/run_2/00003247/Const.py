from cadquery import cq

# Define the length of the rectangular prism.
length = 0.3
# Define the width of the rectangular prism.
width = 0.7
# Define the height of the rectangular prism.
height = 0.3

# Create a rectangular prism using the defined dimensions.
result = cq.Workplane("XY").rect(length, width).extrude(height)

# Verify the dimensions of the created prism.
# The Solid object in cadquery does not have Length, Width, or Height attributes.
# We can verify the dimensions by checking the bounding box of the solid.
bb = result.val().BoundingBox()
assert bb.xlen == length
assert bb.ylen == width
assert bb.zlen == height

# Export the result as an STL file.
result.val().exportStl("Const.stl")