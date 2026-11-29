import cadquery as cq

# Parameters
g_length = 0.5
g_width = 0.5
g_height = 0.633333
cyl_diameter = 0.316667
cyl_height = 0.116667
cavity_length = 0.411666
cavity_width = 0.411666
cavity_depth = 0.533333
cavity_recess = 0.05  # Bottom of cavity is this far from the bottom surface

# 1. Create the rectangular block
doc = cq.Workplane("XY").box(g_length, g_width, g_height)

# 2. Add the cylinder on top, centered
doc = doc.faces(">Z").workplane(centerOption="CenterOfMass").circle(cyl_diameter/2).extrude(cyl_height)

# 3. Hollow out a cavity from the bottom, centered, slightly recessed
# The top of the cavity is (cavity_depth + cavity_recess) above the bottom of the rectangle
# So the cavity's Z position (center) is:
cavity_z = -g_height/2 + cavity_depth/2 + cavity_recess
cavity = (
    cq.Workplane("XY")
    .center(0,0)
    .transformed(offset=(0, 0, cavity_z))
    .box(cavity_length, cavity_width, cavity_depth, centered=(True, True, True))
)
doc = doc.cut(cavity)

# 4. Translate the model so the base of the rectangle is on the ground (z=0)
# Since the block was centered at z=0, its base is at -g_height/2. We need to move it up by g_height/2
model = doc.translate((0, 0, g_height/2))

# 5. Export as STL
model.val().exportStl("CoT_RS.stl")