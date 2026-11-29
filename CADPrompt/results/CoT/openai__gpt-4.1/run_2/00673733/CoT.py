import cadquery as cq

# Parameters
diameter = 0.249945
width = 0.75
z_offset = 0.125404

# First cylinder
cyl1 = cq.Workplane("XY").circle(diameter/2).extrude(width)

# Second cylinder, shifted along Z
cyl2 = cq.Workplane("XY").circle(diameter/2).extrude(width).translate((0, 0, z_offset))

# Subtract the second cylinder from the first to get a crescent
crescent = cyl1.cut(cyl2)

# Translate by half the width in negative Y to center it
crescent_centered = crescent.translate((0, -width/2, 0))

# Export to STL
crescent_centered.val().exportStl("CoT.stl")