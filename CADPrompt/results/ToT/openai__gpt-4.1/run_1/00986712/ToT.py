import cadquery as cq

# Parameters
total_length = 0.875
width = 0.15
height = 1.5
fillet_rad = 0.25
hole_diam = 0.3
hole_pad = -0.639071

# Make base rectangle
base = (
    cq.Workplane("XY")
    .rect(total_length, width)
)

# Fillet two corners along one long edge (let's pick the bottom edge: y = -width/2)
# After extrusion, we'll select the appropriate edges
solid = (
    base
    .extrude(height)
)

# Find the bottom face (smallest Z)
face = solid.faces("<Z").workplane(centerOption="CenterOfBoundBox")

# Fillet two corners on one long edge (e.g., at y = -width/2)
# We get the vertices at y ≈ -width/2 and x = -total_length/2, +total_length/2
verts = solid.faces("<Z").vertices("<Y").vals()
# Sort by X to get left and right
verts = sorted(verts, key=lambda v: v.X)

solid = solid.edges(cq.selectors.NearestToPointSelector((verts[0].X, verts[0].Y, verts[0].Z))).fillet(fillet_rad)
solid = solid.edges(cq.selectors.NearestToPointSelector((verts[1].X, verts[1].Y, verts[1].Z))).fillet(fillet_rad)

# Hole positions: on side with rounded corners, close to each rounded corner, spaced along length
# Compute the positions:
hole_y = -width/2 + 0.01  # Slightly inset from the edge, on the same side as rounded corners
hole_z = hole_pad  # Pad in Z (height)
hole_x_left = -total_length/2 + hole_pad
hole_x_right = total_length/2 - hole_pad

# Drill holes
for hx in [hole_x_left, hole_x_right]:
    solid = solid.faces("<Z").workplane(centerOption="CenterOfBoundBox").pushPoints([(hx, hole_y)]).hole(hole_diam)

# Export as STL
solid.val().exportStl("ToT.stl")