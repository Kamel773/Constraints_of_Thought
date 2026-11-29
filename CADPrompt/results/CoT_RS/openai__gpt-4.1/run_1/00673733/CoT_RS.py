import cadquery as cq

# Parameters
diameter = 0.249945
width = 0.75
offset_z = 0.125404

# First cylinder
cyl1 = cq.Workplane("XY").circle(diameter / 2).extrude(width)

# Second cylinder, translated along Z
cyl2 = cq.Workplane("XY").circle(diameter / 2).extrude(width).translate((0,0,offset_z))

# Subtract the second cylinder from the first to make a crescent
crescent = cyl1.cut(cyl2)

# Center by translating -width/2 in Y
dy = -width/2
crescent = crescent.translate((0, dy, 0))

# Export as STL
crescent.val().exportStl("CoT_RS.stl")