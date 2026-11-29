import cadquery as cq

# Parameters
cylinder_height = 1.23718
cylinder_radius = 0.27226

# Create the cylinder aligned along the Z axis
result = cq.Workplane("XY").circle(cylinder_radius).extrude(cylinder_height)

# Export the result as STL
result.val().exportStl("Const.stl")