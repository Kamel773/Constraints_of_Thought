import cadquery as cq

# Rectangle dimensions
length = 0.875
width = 0.15
height = 1.5
fillet_radius = 0.25

# Hole parameters
hole_diam = 0.3
padding = -0.639071  # negative padding as per instructions

# Create base rectangle
result = (
    cq.Workplane("XY")
    .rect(length, width)
)

# Apply fillet to two corners on the same long edge (let's choose the bottom edge, min Y)
# To do this, extrude first, then fillet edges, then make holes
solid = result.extrude(height)

# Find the two corners on the same long edge (Y = -width/2)
#get all vertical edges along the Y = -width/2 side
edges_to_fillet = (
    solid.edges()
    .filter(lambda e: all(abs(v.toTuple()[1] + width/2) < 1e-5 for v in e.Vertices()))
)
# Only select two vertical edges (at the ends)
filleted = solid.edges(
    cq.selectors.NearestToPointSelector((length/2, -width/2, 0))
).fillet(fillet_radius)
filleted = filleted.edges(
    cq.selectors.NearestToPointSelector((-length/2, -width/2, 0))
).fillet(fillet_radius)

# Now, make holes on the same side as the rounded corners
# Calculate hole Y position (on the -width/2 edge)
hole_y = -width/2 + 0.001  # slightly inset to avoid edge artifacts
# Hole Z position (height): near bottom face, with padding
hole_z = 0 + padding  # near bottom, but with negative padding as requested
# Hole X positions: near each rounded corner, with padding
hole1_x = -length/2 + padding
hole2_x = length/2 + padding

# Place holes
holes = (
    filleted
    .faces("<Y").workplane(origin=(0,0,0))
    .pushPoints([(hole1_x, hole_z), (hole2_x, hole_z)])
    .hole(hole_diam)
)

# Export as STL
holes.val().exportStl("ToT.stl")