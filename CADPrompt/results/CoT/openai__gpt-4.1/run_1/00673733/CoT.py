import cadquery as cq

# Parameters
diameter = 0.249945
width = 0.75
z_translation = 0.125404
# Create the first cylinder
cyl1 = cq.Workplane("XY").circle(diameter/2).extrude(width)
# Create the second cylinder, translated along Z axis
cyl2 = cq.Workplane("XY").circle(diameter/2).extrude(width).translate((0,0,z_translation))
# Subtract the second cylinder from the first to get the crescent shape
crescent = cyl1.cut(cyl2)
# Center the shape by translating by -width/2 in Y direction
crescent_centered = crescent.translate((0, -width/2, 0))
# Export as STL
crescent_centered.val().exportStl("CoT.stl")