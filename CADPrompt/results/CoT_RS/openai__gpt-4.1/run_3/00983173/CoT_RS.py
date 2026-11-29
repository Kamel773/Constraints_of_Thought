import cadquery as cq

# Dimensions (in inches)
square_size = 1.3125
square_thickness = 0.0625
hole_diameter = 0.05
cylinder_outer_dia = 1.0
cylinder_inner_dia = 0.9375
cylinder_height = 0.6875
z_translate = 0.03125

# Create the square base
base = (
    cq.Workplane("XY")
    .rect(square_size, square_size)
    .extrude(square_thickness)
)

# Positions for the four holes (offset from center to near the corners)
hole_offset = (square_size / 2) - 0.1  # 0.1 inch from each edge
hole_positions = [
    ( hole_offset,  hole_offset),
    (-hole_offset,  hole_offset),
    (-hole_offset, -hole_offset),
    ( hole_offset, -hole_offset)
]

# Drill the four holes through the base
base_with_holes = base.faces("<Z").workplane().pushPoints(hole_positions).hole(hole_diameter)

# Create the hollow cylinder (tube)
cylinder = (
    cq.Workplane("XY")
    .circle(cylinder_outer_dia / 2)
    .circle(cylinder_inner_dia / 2)
    .extrude(cylinder_height)
)

# Position the cylinder so that it intersects the center of the square and extends through it
# The base is at Z=0 with height square_thickness, so we want the cylinder to be centered on XY and start below the square
# Let's make the cylinder start at Z = -(cylinder_height - square_thickness)/2 so it extends above and below the square equally
cylinder_z = (square_thickness - cylinder_height) / 2
cylinder = cylinder.translate((0, 0, cylinder_z))

# Combine base and cylinder
assembly = base_with_holes.union(cylinder)

# Translate the whole assembly slightly in the Z axis
assembly = assembly.translate((0, 0, z_translate))

# Export to STL
assembly.val().exportStl("CoT_RS.stl")
