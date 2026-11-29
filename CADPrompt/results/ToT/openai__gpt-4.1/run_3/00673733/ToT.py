import cadquery as cq

# Dimensions
width = 0.75
cyl_diam = 0.249945
cyl_radius = cyl_diam / 2.0
z_offset = 0.125404

# First cylinder
cyl1 = cq.Workplane("XY").circle(cyl_radius).extrude(width)

# Second cylinder, translated along Z-axis
cyl2 = cq.Workplane("XY").circle(cyl_radius).extrude(width).translate((0, 0, z_offset))

# Crescent: subtract second from first
crescent = cyl1.cut(cyl2)

# Center shape by translating -width/2 in Y direction
crescent = crescent.translate((0, -width/2, 0))

# Export to STL
crescent.val().exportStl("ToT.stl")