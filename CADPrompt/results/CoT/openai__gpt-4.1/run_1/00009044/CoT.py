import cadquery as cq

# Create the main cylinder
cylinder = cq.Workplane("XY").circle(1.5/2).extrude(0.375)

# Create the central cutout
cutout = cq.Workplane("XY").circle(0.237219/2).extrude(0.375)

# Subtract the cutout from the main cylinder
result = cylinder.cut(cutout)

# Export as STL
result.val().exportStl("CoT.stl")