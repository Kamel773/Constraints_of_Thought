from cadquery import cq

# Define the dimensions of the rectangular prism
length = 1.0
width = 0.75
height = 0.75
cylinder_diameter = 0.5
cylinder_height = height

# Create a rectangular prism with the specified dimensions
rectangular_prism = cq.Workplane("XY").rect(length, width).extrude(height)

# Extrude the rectangular prism to create a 3D solid
e = rectangular_prism

# Create a hollow cylinder with the specified dimensions
hollow_cylinder = (cq.Workplane("XY")
                   .circle(cylinder_diameter / 2)
                   .extrude(cylinder_height)
                   .faces("<Z").fillet(0.1))

# Position the hollow cylinder at the center of the rectangular prism
hollow_cylinder = hollow_cylinder.translate((length / 2 - cylinder_diameter / 2, width / 2 - cylinder_diameter / 2, 0))

# Combine the extruded prism and the hollow cylinder using Boolean operations
final_object = e.cut(hollow_cylinder)

# Save the final object as an STL file
final_object.val().exportStl("Const.stl")