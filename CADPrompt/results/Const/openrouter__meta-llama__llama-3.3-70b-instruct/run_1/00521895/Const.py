from cadquery import cq

# Create a rectangular base plate with specified dimensions.
length = 1.0
width = 0.75
height = 0.75
rect_prism = cq.Workplane("XY").rect(length, width).extrude(height)

# Define the dimensions of the hollow cylinder.
cylinder_diameter = 0.5
cylinder_height = 0.75

# Create the hollow cylinder.
hollow_cylinder = cq.Workplane("XY").circle(cylinder_diameter / 2).extrude(cylinder_height)

# Position the cylinder at the center of the rectangular prism.
# Since CadQuery's workplane is already centered, no additional alignment is needed.

# Subtract the hollow cylinder from the rectangular prism to create the final object.
final_object = rect_prism - hollow_cylinder

# Export the final object as an STL file.
final_object.val().exportStl("Const.stl")