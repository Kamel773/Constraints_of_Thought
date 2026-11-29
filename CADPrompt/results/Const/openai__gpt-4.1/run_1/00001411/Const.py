import cadquery as cq

# Parameters
radius = 0.014425
height = 1.5

# Create a cylinder centered on the origin, aligned with the z-axis
result = cq.Workplane('XY').circle(radius).extrude(height/2, both=True)

# Export as STL
result.val().exportStl("Const.stl")