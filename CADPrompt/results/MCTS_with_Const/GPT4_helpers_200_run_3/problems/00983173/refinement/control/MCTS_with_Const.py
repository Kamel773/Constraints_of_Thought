import cadquery as cq

# Constants (inches)
SQUARE_SIZE = 1.3125
SQUARE_THICKNESS = 0.0625
HOLE_DIAM = 0.05
CYL_OUTER_DIAM = 1.0
CYL_INNER_DIAM = 0.9375
CYL_HEIGHT = 0.6875
Z_TRANSLATE = 0.03125

# Calculate positions for holes (near corners, inset from edge)
INSET = 0.1  # reasonable inset so the holes don't break the corners
half = SQUARE_SIZE / 2.0
positions = [
    ( half - INSET,  half - INSET),
    (-half + INSET,  half - INSET),
    (-half + INSET, -half + INSET),
    ( half - INSET, -half + INSET)
]

# Create square base
base = (
    cq.Workplane("XY")
    .rect(SQUARE_SIZE, SQUARE_SIZE)
    .extrude(SQUARE_THICKNESS)
)

# Add 4 corner holes (drill through the thickness)
base = (
    base.faces("+Z")
    .workplane(centerOption="CenterOfMass")
    .pushPoints(positions)
    .hole(HOLE_DIAM, depth=SQUARE_THICKNESS)
)

# Create the hollow cylinder (centered at origin)
cyl = (
    cq.Workplane("XY")
    .circle(CYL_OUTER_DIAM/2)
    .circle(CYL_INNER_DIAM/2)
    .extrude(CYL_HEIGHT)
)

# Position the cylinder so it intersects the base in the middle and extends through it:
# The base is from z=0 to z=SQUARE_THICKNESS. The cylinder should be centered on XY,
# and reach below and above the plate. We'll align the bottom of the cylinder with z=0.

# Union the base and the cylinder
assembly = base.union(cyl)

# Translate the entire assembly up by Z_TRANSLATE
result = assembly.translate((0, 0, Z_TRANSLATE))

result.val().exportStl("MCTS_with_Const.stl")
