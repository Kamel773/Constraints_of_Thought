import cadquery as cq

# Parameters
diameter = 0.27226 * 2
height = 1.23718

# Create the cylinder
result = cq.Workplane("XY").circle(0.27226).extrude(height)

# Export to STL
result.val().exportStl("ToT.stl")