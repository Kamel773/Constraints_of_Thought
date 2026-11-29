from cadquery import cq

# Define the dimensions of the rectangular prism
length = 1.23418
width = 0.617188
height = 0.75

cylinder_diameter = 0.380469
cylinder_height = 0.140625

cylinder_radius = cylinder_diameter / 2

cylinder_spacing = (length - 2 * cylinder_diameter) / 2 - 0.118359

# Create the rectangular prism
prism = cq.Workplane("XY").rect(length, width).extrude(height)

# Create the two cylinders
cylinder1 = cq.Workplane("XY").circle(cylinder_radius).extrude(cylinder_height)
translations = [(cylinder_spacing/2 + cylinder_radius, 0, 0), (-cylinder_spacing/2 - cylinder_radius, 0, 0)]
cylinders = [cylinder1.translate((tx, ty, tz)) for tx, ty, tz in translations]

# Combine the rectangular prism and the two cylinders into a single object
object = prism.union(*cylinders)

# Save the object as an STL file
object.val().exportStl("Const.stl")