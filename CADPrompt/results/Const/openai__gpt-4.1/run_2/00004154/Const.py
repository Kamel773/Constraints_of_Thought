import cadquery as cq

# Step 1: Create the rectangular box with specified dimensions
length = 0.70588
width = 0.40809
height = 0.22059
box = cq.Workplane("XY").box(length, width, height)

# Step 2: Apply a fillet to all vertical edges (edges parallel to Z axis) with radius 0.08
fillet_radius = 0.08
# Select vertical edges (parallel to Z axis)
vertical_edges = box.edges('|Z')
box = vertical_edges.fillet(fillet_radius)

# Step 3: Translate the box so its base is centered at the origin in the XY plane
# The box was created centered at (0,0,0), so the base is at z = -height/2
# To center the base at the origin, move up by height/2
box = box.translate((0, 0, height / 2))

# Export the result
box.val().exportStl("Const.stl")