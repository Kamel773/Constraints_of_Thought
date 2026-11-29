import cadquery as cq

# Dimensions
width = 0.75
outer_diameter = 0.249945
z_offset = 0.125404

# First cylinder
cyl1 = cq.Workplane('XY').circle(outer_diameter / 2).extrude(width)

# Second cylinder, offset along Z-axis
cyl2 = cq.Workplane('XY').circle(outer_diameter / 2).extrude(width).translate((0, 0, z_offset))

# Subtract to make crescent
crescent = cyl1.cut(cyl2)

# Center by translating by half the width in -Y direction
crescent_centered = crescent.translate((0, -width/2, 0))

# Export
crescent_centered.val().exportStl("CoT.stl")