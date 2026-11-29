import cadquery as cq

# Parameters
length = 0.25       # X-direction
width = 0.75        # Y-direction
plate_height = 0.02 # Z-direction (thickness)
cyl_diam = 0.07
cyl_radius = cyl_diam / 2
cyl_height = 0.04

# 1. Sketch rectangle base (centered at (0,0))
result = (
    cq.Workplane("XY")
    .rect(length, width)
    .extrude(plate_height)
)

# 2. Determine positions for the two cylinders
# Place them on one end (along width-edge), adjacent, fully on the plate
y_pos = width / 2 - cyl_radius  # Along +Y edge
# x-positions: centers separated by 0.07 (touching), rightmost at (length/2 - cyl_radius), next to the left
x2 = length/2 - cyl_radius  # rightmost
x1 = x2 - cyl_diam          # left cylinder center

# 3. On the top face, draw two circles and extrude
result = (
    result.faces("+Z")
    .workplane(centerOption="CenterOfMass")
    .pushPoints([(x1, y_pos), (x2, y_pos)])
    .circle(cyl_radius)
    .extrude(cyl_height)
)

# Export to STL
result.val().exportStl("Const.stl")