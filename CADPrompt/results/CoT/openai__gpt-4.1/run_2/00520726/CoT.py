import cadquery as cq

# Dimensions
rect_length = 0.5
rect_width = 0.5
rect_height = 0.633333
cyl_height = 0.116667
cyl_diameter = 0.316667
cavity_length = 0.411666
cavity_width = 0.411666
cavity_depth = 0.533333
cavity_recess = 0.05  # Distance cavity is recessed above the bottom

# 1. Create the main rectangular block (centered at origin)
block = cq.Workplane("XY").box(rect_length, rect_width, rect_height)

# 2. Add the cylinder on top, centered
block = (
    block
    .faces("+Z")
    .workplane(centerOption='CenterOfBoundBox')
    .circle(cyl_diameter/2)
    .extrude(cyl_height)
)

# 3. Hollow out the cavity from the bottom, recessed by cavity_recess
cavity = (
    cq.Workplane("XY")
    .box(cavity_length, cavity_width, cavity_depth, centered=(True,True,False))
    .translate((0, 0, cavity_recess))
)
# Subtract the cavity from the block
block = block.cut(cavity)

# 4. Translate so base of rectangle aligns with ground plane (Z=0)
# By default, box is centered on Z=0, so base is at -rect_height/2.
# Move up by rect_height/2
block = block.translate((0, 0, rect_height/2))

# 5. Export to STL
block.val().exportStl("CoT.stl")