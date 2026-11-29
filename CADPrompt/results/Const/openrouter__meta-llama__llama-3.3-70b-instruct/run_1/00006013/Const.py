from cadquery import cq

# Create a rectangular base plate with specified dimensions.
base_plate = cq.Workplane("XY").rect(0.42, 0.75)

# Extrude the rectangular base plate to create a 3D object.
result = base_plate.extrude(0.015)

# Save the result as an STL file
result.val().exportStl("Const.stl")