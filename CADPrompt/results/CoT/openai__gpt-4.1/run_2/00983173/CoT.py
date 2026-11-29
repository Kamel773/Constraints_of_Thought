import cadquery as cq

# Square base dimensions
square_size = 1.3125  # inches
square_thickness = 0.0625  # inches

# Hole parameters
hole_diameter = 0.05  # inches
offset = 0.125  # distance from each edge to hole center (adjust as needed)

# Cylinder parameters
cyl_outer_diam = 1.0  # inches
cyl_inner_diam = 0.9375  # inches
cyl_height = 0.6875  # inches

# Z translation for the whole assembly
z_translate = 0.03125  # inches

# Step 1: Create the square base
base = (
    cq.Workplane("XY")
    .rect(square_size, square_size)
    .extrude(square_thickness)
)

# Step 2: Add four corner holes
hole_positions = [
    (( square_size/2 - offset),  ( square_size/2 - offset)),  # Top Right
    ((-square_size/2 + offset),  ( square_size/2 - offset)),  # Top Left
    ((-square_size/2 + offset), (-square_size/2 + offset)),  # Bottom Left
    (( square_size/2 - offset), (-square_size/2 + offset)),  # Bottom Right
]

for (x, y) in hole_positions:
    base = base.faces("<Z").workplane(centerOption="CenterOfMass").pushPoints([(x, y)]).hole(hole_diameter)

# Step 3: Create the hollow cylinder
cylinder = (
    cq.Workplane("XY")
    .circle(cyl_outer_diam/2)
    .circle(cyl_inner_diam/2)
    .extrude(cyl_height)
)

# Step 4: Position the cylinder so that it is centered on the square and extends through it
# The base is at z=0 (thickness square_thickness). To make the cylinder intersect and extend through,
# Place the base of the cylinder at z = - (cyl_height - square_thickness)/2
cyl_z = (square_thickness - cyl_height)/2
cylinder = cylinder.translate((0, 0, cyl_z))

# Step 5: Combine base and cylinder
assembly = base.union(cylinder)

# Step 6: Translate the whole assembly in Z
assembly = assembly.translate((0, 0, z_translate))

# Step 7: Export
assembly.val().exportStl("CoT.stl")
