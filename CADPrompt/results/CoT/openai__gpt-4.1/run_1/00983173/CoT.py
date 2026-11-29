import cadquery as cq

# Dimensions
square_size = 1.3125   # inches
square_thickness = 0.0625
hole_diameter = 0.05
cylinder_outer_dia = 1.0
cylinder_inner_dia = 0.9375
cylinder_height = 0.6875
z_translate = 0.03125

# Create the square plate
plate = (
    cq.Workplane("XY")
    .rect(square_size, square_size)
    .extrude(square_thickness)
)

# Hole positions (offset from center)
hole_offset = (square_size/2 - 0.1)  # 0.1" in from each edge
hole_positions = [
    ( hole_offset,  hole_offset),
    (-hole_offset,  hole_offset),
    (-hole_offset, -hole_offset),
    ( hole_offset, -hole_offset),
]

# Add four holes near corners
for pos in hole_positions:
    plate = (
        plate.faces("+Z")
        .workplane(centerOption='CenterOfMass')
        .pushPoints([pos])
        .hole(hole_diameter)
    )

# Create hollow cylinder (tube)
tube = (
    cq.Workplane("XY")
    .circle(cylinder_outer_dia/2)
    .circle(cylinder_inner_dia/2)
    .extrude(cylinder_height)
)

# Move tube so it intersects the center of the square plate,
# extending equally above and below the plate.
# Plate is at Z=0 to Z=square_thickness, so center the tube at Z = square_thickness/2
# so it extends up and down from there
# But since plate is thin and tube is tall, the tube will extend well above and below the plate.
# No translation needed in X or Y, just in Z.
tube = tube.translate((0, 0, square_thickness/2 - cylinder_height/2))

# Combine plate and tube
assembly = plate.union(tube)

# Apply final Z translation to whole assembly
assembly = assembly.translate((0, 0, z_translate))

# Export to STL
assembly.val().exportStl("CoT.stl")
