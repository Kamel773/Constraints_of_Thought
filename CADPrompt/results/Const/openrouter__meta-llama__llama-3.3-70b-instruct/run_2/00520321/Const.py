from cadquery import cq

# Define the dimensions of the rectangular prism
length = 1.23418
width = 0.617188
height = 0.75

cylinder_diameter = 0.380469
cylinder_height = 0.140625
padding = 0.118359

# Calculate the spacing between the cylinders
spacing = (length - 2 * cylinder_diameter) /2 - padding

# Create the rectangular prism
prism = cq.Workplane("XY").rect(length, width).extrude(height)

# Create the first cylinder
cylinder1 = (cq.Workplane("XY")
                .moveTo(-length / 2 + cylinder_diameter / 2+ spacing, 0)
                .circle(cylinder_diameter / 2)
                .extrude(-cylinder_height))

# Create the second cylinder
cylinder2 = (cq.Workplane("XY")
                .moveTo(length / 2 - cylinder_diameter / 2- spacing, 0)
                .circle(cylinder_diameter / 2)
                .extrude(-cylinder_height))

# Combine the rectangular prism and the two cylinders into a single object
object = prism.union(cylinder1).union(cylinder2)

# Export the object as an STL file
object.val().exportStl("Const.stl")