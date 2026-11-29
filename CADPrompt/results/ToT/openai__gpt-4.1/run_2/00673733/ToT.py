import cadquery as cq

# Parameters
diameter = 0.249945
width = 0.75
z_shift = 0.125404

# First cylinder
cyl1 = cq.Workplane("XY").circle(diameter/2).extrude(width)

# Second cylinder, shifted along Z
cyl2 = cq.Workplane("XY").circle(diameter/2).extrude(width).translate((0, 0, z_shift))

# Subtract to create crescent
crescent = cyl1.cut(cyl2)

# Center by translating in -Y by half the width
crescent = crescent.translate((0, -width/2, 0))

# Export to STL
crescent.val().exportStl("ToT.stl")