import cadquery as cq

# Box dimensions
length = 0.70588
width = 0.40809
height = 0.22059
fillet_radius = 0.08

# Step 1: Create the box centered at the origin
box = cq.Workplane("XY").box(length, width, height)

# Step 2: Select the vertical edges for filleting
# Vertical edges are parallel to the Z axis (direction=(0,0,1))
vertical_edges = box.edges('|Z')

# Step 3: Apply the fillet to the vertical edges
box = vertical_edges.fillet(fillet_radius)

# Step 4: Translate so that the base is centered at the origin
# The box is centered at (0,0,0) by default, so move down by half the height
box = box.translate((0, 0, -height/2))

# Step 5: Export to STL
box.val().exportStl("CoT_RS.stl")
