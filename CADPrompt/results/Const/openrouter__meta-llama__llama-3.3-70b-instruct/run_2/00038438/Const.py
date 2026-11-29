from cadquery import cq

# Define the dimensions of the rhombus
length = 0.375
width = 0.11438
height = 0.75

# Create a 2D rhombus shape with the given dimensions
rhombus = cq.Workplane("XY").rect(length, width).extrude(height).fillet(0.05)

# Finalize the 3D CAD object as a solid and export the solid object as an STL file
rhombus.val().exportStl("Const.stl")