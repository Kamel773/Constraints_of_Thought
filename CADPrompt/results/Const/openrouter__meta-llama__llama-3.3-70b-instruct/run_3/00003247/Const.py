from cadquery import cq

# Define the dimensions of the rectangular prism
length = 0.3
width = 0.7
height = 0.3

# Create a rectangular base plate with the given width and length
base_plate = cq.Workplane("XY").rect(width, length)

# Extrude the base plate to the specified height to form the prism
prism = base_plate.extrude(height)

# Verify the resulting prism's dimensions match the specified constraints
# Note: The Length, Width, and Height attributes do not exist in the Solid object.
#       We can calculate these values manually or use the BoundingBox of the Solid.
bb = prism.val().BoundingBox()
assert round(bb.xlen, 6) == round(width, 6)
assert round(bb.ylen, 6) == round(length, 6)
assert round(bb.zlen, 6) == round(height, 6)

# Export the prism as an STL file
prism.val().exportStl("Const.stl")