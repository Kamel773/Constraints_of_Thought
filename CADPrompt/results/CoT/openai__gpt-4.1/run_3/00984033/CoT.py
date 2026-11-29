import cadquery as cq

# Parameters
dx = 1.5           # Length of plate (X)
dy = 0.017559      # Width of plate (Y)
dz = 0.546823      # Height/thickness of plate (Z)
hole_d = 0.301003  # Diameter of holes
hole_r = hole_d / 2
# Hole positions
hole_offset_x = 0.446488     # Distance from left edge to center of first hole
hole_offset_y = 0.050167     # Distance from top edge to center of holes
hole_spacing = hole_d + 0.050167 # Center-to-center spacing along X

# Create the base plate (centered at origin)
plate = (
    cq.Workplane("XY")
    .box(dx, dy, dz, centered=(True, True, False))
)

# Calculate Y position for holes (since box is centered, Y runs from -dy/2 to +dy/2)
hole_center_y = (dy / 2) - hole_offset_y
# Z position for holes (on top face)
hole_center_z = dz

# X positions for the three holes
hole_centers_x = [
    (-dx / 2) + hole_offset_x,
    (-dx / 2) + hole_offset_x + hole_spacing,
    (-dx / 2) + hole_offset_x + 2 * hole_spacing
]

# Drill the holes
for x in hole_centers_x:
    plate = (
        plate.faces(">Z")
        .workplane(centerOption="CenterOfMass")
        .pushPoints([(x, hole_center_y)])
        .hole(hole_d)
    )

# Rotate the part 180 deg around Z axis
plate = plate.rotate((0,0,0), (0,0,1), 180)

# Export to STL
plate.val().exportStl("CoT.stl")
