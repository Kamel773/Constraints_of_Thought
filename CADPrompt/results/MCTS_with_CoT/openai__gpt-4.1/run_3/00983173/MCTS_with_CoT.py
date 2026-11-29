import cadquery as cq

# Dimensions (all in inches)
square_size = 1.3125
square_thickness = 0.0625
hole_diameter = 0.05
hole_offset = 0.125  # Distance from each edge to center of hole
cyl_outer_dia = 1.0
cyl_inner_dia = 0.9375
cyl_height = 0.6875
z_translate = 0.03125

# Create base square plate
plate = (
    cq.Workplane('XY')
    .rect(square_size, square_size)
    .extrude(square_thickness)
)

# Calculate hole positions (near each corner)
hole_positions = [
    ((square_size / 2 - hole_offset),  (square_size / 2 - hole_offset)),
    (-(square_size / 2 - hole_offset), (square_size / 2 - hole_offset)),
    (-(square_size / 2 - hole_offset), -(square_size / 2 - hole_offset)),
    ((square_size / 2 - hole_offset),  -(square_size / 2 - hole_offset))
]

# Cut four small through holes
for x, y in hole_positions:
    plate = (
        plate.faces('>Z')
        .workplane(centerOption='CenterOfMass')
        .pushPoints([(x, y)])
        .hole(hole_diameter)
    )

# Create hollow cylinder (tube)
cylinder = (
    cq.Workplane('XY')
    .circle(cyl_outer_dia / 2)
    .circle(cyl_inner_dia / 2)
    .extrude(cyl_height)
)

# Position cylinder so it intersects the square in the middle and extends through it
# The cylinder should start at -square_thickness/2 (flush with bottom), so we move it down
cylinder = cylinder.translate((0, 0, -square_thickness / 2))

# Combine plate and cylinder
result = plate.union(cylinder)

# Translate the whole assembly along Z axis by approximately 0.03125 inches
result = result.translate((0, 0, z_translate))

# Export result
result.val().exportStl("MCTS_with_CoT.stl")