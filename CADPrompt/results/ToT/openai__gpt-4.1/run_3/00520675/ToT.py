import cadquery as cq

# Create a cylinder with height 0.6 and diameter 1.5
cyl = cq.Workplane("XY").circle(1.5/2).extrude(0.6)

# Shell the top face inward by 0.075
# The top face is at z=0.6, so we select it by its normal
cyl = cyl.faces("+Z").shell(-0.075)

# Move the cylinder so its base is centered at the origin
# Shift it down by half its height
cyl = cyl.translate((0, 0, -0.6/2))

# Export to STL
cyl.val().exportStl("ToT.stl")