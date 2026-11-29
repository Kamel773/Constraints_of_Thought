from cadquery import cq

# Create a workplane to define the base of the cylinder
workplane = cq.Workplane("XY")

# Define the cylinder's dimensions, including its height and radius
height = 1.23718
radius = 0.27226

cylinder = workplane.circle(radius).extrude(height)

# Save the solid object as an STL file
cylinder.val().exportStl("Const.stl")