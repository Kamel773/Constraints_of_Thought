import cadquery as cq

# Box dimensions
length = 0.70588
width = 0.40809
height = 0.22059
fillet_radius = 0.08

# Create the box centered at (0, 0, 0)
box = cq.Workplane('XY').box(length, width, height)

# Select vertical edges (parallel to Z) for fillet
vertical_edges = box.edges('|Z')
box = vertical_edges.fillet(fillet_radius)

# Move box so its base is centered at the origin (base z=0)
box = box.translate((0, 0, height/2))

# Export to STL
box.val().exportStl('ToT.stl')