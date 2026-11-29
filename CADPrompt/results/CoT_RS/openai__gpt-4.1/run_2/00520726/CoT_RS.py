import cadquery as cq

# Dimensions
g_length = 0.5  # rectangle length
g_width = 0.5   # rectangle width
g_height = 0.633333  # rectangle height
cyl_height = 0.116667
cyl_diam = 0.316667
cav_length = 0.411666
cav_width = 0.411666
cav_depth = 0.533333
cav_recess = 0.05  # bottom thickness

# 1. Create base rectangular block
block = cq.Workplane("XY").box(g_length, g_width, g_height, centered=(True, True, False))
# Now the base sits at Z=0

# 2. Add cylinder on top, centered
cyl_center_z = g_height  # since block base is at Z=0, top is at Z=g_height
cylinder = (
    cq.Workplane("XY")
    .transformed(offset=(0, 0, g_height))
    .circle(cyl_diam / 2)
    .extrude(cyl_height)
)

model = block.union(cylinder)

# 3. Cut cavity from bottom, centered, recessed by cav_recess
# Cavity bottom will be at Z = cav_recess, so cavity top at Z = cav_recess + cav_depth
cav_z = cav_recess  # starting Z of cavity
cavity = (
    cq.Workplane("XY")
    .transformed(offset=(0, 0, cav_z))
    .box(cav_length, cav_width, cav_depth, centered=(True, True, False))
)

model = model.cut(cavity)

# 4. The block base already aligned with ground plane (Z=0)

# 5. Export as STL
model.val().exportStl("CoT_RS.stl")