import cadquery as cq

# Parameters
square_size = 1.3125  # inches
square_thickness = 0.0625  # inches
hole_diameter = 0.05  # inches
hole_offset = 0.13  # distance from each edge to hole center (adjustable)

cyl_outer_dia = 1.0  # inches
cyl_inner_dia = 0.9375  # inches
cyl_height = 0.6875  # inches

z_translate = 0.03125  # inches

# Create base square plate
plate = (
    cq.Workplane("XY")
    .rect(square_size, square_size)
    .extrude(square_thickness)
)

# Positions for holes (relative to plate center)
hole_dist = (square_size / 2) - hole_offset
hole_positions = [
    ( hole_dist,  hole_dist),
    ( hole_dist, -hole_dist),
    (-hole_dist,  hole_dist),
    (-hole_dist, -hole_dist)
]

# Drill holes near the corners
plate_with_holes = (
    plate.faces("<Z")
    .workplane()
    .pushPoints(hole_positions)
    .hole(hole_diameter)
)

# Create hollow cylinder (tube)
tube = (
    cq.Workplane("XY")
    .circle(cyl_outer_dia / 2)
    .circle(cyl_inner_dia / 2)
    .extrude(cyl_height)
)

# Move tube so it passes through and is centered on the plate
# The plate base is at Z=0 to Z=square_thickness; tube base at Z=-(cyl_height/2-square_thickness/2)
# so that it extends equally above and below the plate
# But per instruction, it "intersects the square in the middle and extends through it"
# So center both at Z=0, then translate whole assembly in Z

assembly = (
    plate_with_holes
    .union(
        tube.translate((0, 0, (square_thickness - cyl_height)/2))
    )
    .translate((0, 0, z_translate))
)

# Export as STL
assembly.val().exportStl("CoT.stl")
