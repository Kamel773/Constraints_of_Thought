import cadquery as cq

# Define parameters
radius = 0.014425
height = 1.5

# Create a vertically oriented cylinder along the Z axis
result = cq.Workplane("XY").circle(radius).extrude(height)

# Export the result as STL
result.val().exportStl("Const.stl")