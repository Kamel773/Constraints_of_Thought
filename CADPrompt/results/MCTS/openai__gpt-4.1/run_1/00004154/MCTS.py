import cadquery as cq

# Box dimensions
length = 0.70588
width = 0.40809
height = 0.22059
fillet_radius = 0.08

# Step 1: Create the box (centered at origin)
box = cq.Workplane("XY").box(length, width, height)

# Step 2: Apply fillet to all four vertical edges
# Select the four vertical edges by filtering edges parallel to the Z axis
box = box.edges("|Z").fillet(fillet_radius)

# Step 3: Translate the box so its base is centered at the origin
# The box is currently centered at the global origin. To align its base centered at (0,0,0), move down by half the height.
box = box.translate((0, 0, height / 2))

# Export the model as STL
box.val().exportStl("MCTS.stl")