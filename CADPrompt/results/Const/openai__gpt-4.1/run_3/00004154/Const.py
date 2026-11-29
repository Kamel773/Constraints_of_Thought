import cadquery as cq

# Step 1: Define dimensions
length = 0.70588
width = 0.40809
height = 0.22059
fillet_radius = 0.08

# Create the box centered at (0,0,0) by default (CadQuery's default is centered on all axes)
box = cq.Workplane("XY").box(length, width, height)

# Step 2: Fillet all vertical edges
# Vertical edges are those parallel to the Z axis
# We'll select edges that are parallel to the Z axis for filleting
box = box.edges("|Z").fillet(fillet_radius)

# Step 3: Translate so that base is at z=0 and center is at (0,0)
# The box was created centered at (0,0,0), so its base is at z = -height/2
# So translate by (0, 0, height/2)
box = box.translate((0, 0, height/2))

# Export as STL
box.val().exportStl("Const.stl")