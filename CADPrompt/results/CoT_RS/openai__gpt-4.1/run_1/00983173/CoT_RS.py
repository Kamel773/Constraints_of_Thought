import cadquery as cq

# Parameters
square_size = 1.3125  # inches
square_thickness = 0.0625  # inches
hole_dia = 0.05  # inches
hole_offset = 0.125  # distance from each edge to hole center

cyl_outer_dia = 1.0  # inches
cyl_inner_dia = 0.9375  # inches
cyl_height = 0.6875  # inches

z_translate = 0.03125  # inches

# Step 1: Create the square plate
plate = (
    cq.Workplane("XY")
    .rect(square_size, square_size)
    .extrude(square_thickness)
)

# Step 2: Add four corner holes
hole_positions = [
    ( square_size/2 - hole_offset,  square_size/2 - hole_offset),
    (-square_size/2 + hole_offset,  square_size/2 - hole_offset),
    ( square_size/2 - hole_offset, -square_size/2 + hole_offset),
    (-square_size/2 + hole_offset, -square_size/2 + hole_offset)
]

for (x, y) in hole_positions:
    plate = plate.faces('>Z').workplane().pushPoints([(x, y)]).hole(hole_dia)

# Step 3: Create hollow cylinder
cylinder = (
    cq.Workplane("XY")
    .circle(cyl_outer_dia/2)
    .circle(cyl_inner_dia/2)
    .extrude(cyl_height)
)

# Step 4: Move cylinder so it passes through the plate (centered)
# The bottom of the cylinder should be below the plate so it extends through
# Place the cylinder so that its base is at -(cyl_height - square_thickness)/2
cylinder = cylinder.translate((0, 0, (square_thickness - cyl_height)/2))

# Step 5: Combine plate and cylinder
assembly = plate.union(cylinder)

# Step 6: Translate the whole assembly in Z by z_translate
assembly = assembly.translate((0, 0, z_translate))

# Step 7: Export as STL
assembly.val().exportStl("CoT_RS.stl")
