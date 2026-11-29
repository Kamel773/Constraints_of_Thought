import cadquery as cq

# Dimensions
outer_side = 1.5
outer_fillet = 0.157235
height = 0.655147
inner_side = 1.44759
inner_fillet = 0.13103

# 1. Sketch the outer square with filleted corners
# Filleting vertical edges after extrusion may fail if the fillet radius is too large for the geometry.
# Safer method: fillet corners on 2D and extrude.
outer = (
    cq.Workplane("XY")
    .rect(outer_side, outer_side)
    .vertices()
    .fillet(outer_fillet)
    .extrude(height)
)

# 2. On the top face, sketch the inner square with filleted corners and cut it through
# Do the same: fillet on 2D profile, then cut
mold = (
    outer
    .faces("+Z")
    .workplane(centerOption="CenterOfBoundBox")
    .rect(inner_side, inner_side)
    .vertices()
    .fillet(inner_fillet)
    .cutBlind(height)  # Use positive height to cut down from the top
)

# 3. Center the object vertically
mold = mold.translate((0, 0, height / 2))

# Export to STL
mold.val().exportStl("MCTS.stl")