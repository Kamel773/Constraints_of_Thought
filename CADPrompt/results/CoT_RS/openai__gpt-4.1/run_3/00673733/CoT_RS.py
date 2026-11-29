import cadquery as cq

# Parameters
diameter = 0.249945
width = 0.75
z_offset = 0.125404

# First cylinder
cyl1 = cq.Workplane("XY").circle(diameter / 2).extrude(width)

# Second cylinder, translated along Z-axis
cyl2 = cq.Workplane("XY").circle(diameter / 2).extrude(width).translate((0, 0, z_offset))

# Subtract second cylinder from first to form crescent
crescent = cyl1.cut(cyl2)

# Translate result by half the width in the negative Y direction to center
crescent = crescent.translate((0, -width / 2, 0))

# Export to STL
crescent.val().exportStl("CoT_RS.stl")
