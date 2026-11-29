import cadquery as cq

# Dimensions
width = 0.75
outer_diameter = 0.249945
translate_z = 0.125404

# Step 1: Create the first cylinder
cyl1 = cq.Workplane("XY").circle(outer_diameter / 2).extrude(width)

# Step 2: Create the second cylinder and translate it along Z
cyl2 = cq.Workplane("XY").circle(outer_diameter / 2).extrude(width).translate((0, 0, translate_z))

# Step 3: Subtract the second cylinder from the first to form a crescent
crescent = cyl1.cut(cyl2)

# Step 4: Translate the shape by half the width in the negative Y direction to center it
crescent_centered = crescent.translate((0, -width / 2, 0))

# Export as STL
crescent_centered.val().exportStl("CoT_RS.stl")