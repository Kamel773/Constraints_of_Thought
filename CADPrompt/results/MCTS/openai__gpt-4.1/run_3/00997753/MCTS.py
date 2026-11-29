import cadquery as cq

# Parameters
outer_side = 1.5
outer_fillet = 0.157235
inner_side = 1.44759
inner_fillet = 0.13103
height = 0.655147

# 1. Sketch outer square and extrude
outer_square = (
    cq.Workplane("XY")
    .rect(outer_side, outer_side)
    .extrude(height)
)

# 2. Fillet the vertical edges of the solid (not all edges; only those parallel to Z)
mold = outer_square.edges("|Z").fillet(outer_fillet)

# 3. On the top face, sketch the inner square and cut it
inner_cut = (
    mold.faces("+Z")
    .workplane(centerOption="CenterOfBoundBox")
    .rect(inner_side, inner_side)
    .cutBlind(-height + 2 * outer_fillet)
    # To avoid zero-thickness and ensure inner_cut does not touch or cross the outer fillet
)

# 4. Fillet the vertical inner edges of the cut (those parallel to Z and inside the pocket)
# Select inner vertical edges only (those whose X and Y are within the inner square)
# safer to filter for edges inside the pocket
inner_edges = inner_cut.edges("|Z").filter(lambda e: min(abs(v.toTuple()[0]) for v in e.Vertices()) < (inner_side/2 + 1e-5))
final_mold = inner_edges.fillet(inner_fillet)

# 5. Export as STL
final_mold.val().exportStl("MCTS.stl")