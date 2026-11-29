from cadquery import cq

# Create a rectangular base plate with specified dimensions.
base_plate = cq.Workplane("XY").rect(0.59437, 0.44577)

# Extrude the base plate to the specified height to form the rectangular prism.
rectangular_prism = base_plate.extrude(0.37148)

# Verify the rectangular prism's dimensions and alignment.
# This step is not necessary in the code as it's already defined in the constraints.

# Export the rectangular prism as an STL file.
rectangular_prism.val().exportStl("Const.stl")