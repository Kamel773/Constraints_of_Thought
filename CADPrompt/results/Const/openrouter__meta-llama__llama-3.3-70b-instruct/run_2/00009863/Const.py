from cadquery import cq

# Define the dimensions of the rectangular prism
length = 1.5
width = 0.83721
height = 0.07849

# Create a rectangular prism with the given dimensions
cq_workplane = cq.Workplane("XY").rect(length/2, width/2).extrude(height)

# Position the prism such that its base is centered on the origin in the XY plane
cq_workplane = cq_workplane.translate((0, 0, height/2))

# Export the solid object as an STL file
cq_workplane.val().exportStl("Const.stl")