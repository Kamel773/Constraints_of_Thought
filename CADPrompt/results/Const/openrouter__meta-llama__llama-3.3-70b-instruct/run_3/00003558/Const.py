from cadquery import cq

# Define the dimensions of the rectangular prism
length = 0.59437
width = 0.44577
height = 0.37148

# Create a rectangular prism using the defined dimensions
rectangular_prism = (cq.Workplane("XY")
                    .rect(length, width)
                    .extrude(height))

# Verify the rectangular prism's dimensions
assert rectangular_prism.val().BoundingBox().xmin == -length/2
assert rectangular_prism.val().BoundingBox().xmax == length/2
assert rectangular_prism.val().BoundingBox().ymin == -width/2
assert rectangular_prism.val().BoundingBox().ymax == width/2
assert rectangular_prism.val().BoundingBox().zmin == 0
assert rectangular_prism.val().BoundingBox().zmax == height

# Export the rectangular prism as an STL file
rectangular_prism.val().exportStl("Const.stl")