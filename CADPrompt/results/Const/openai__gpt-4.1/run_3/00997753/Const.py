import cadquery as cq

# Parameters
outer_length = 1.5
outer_width = 1.5
outer_fillet = 0.157235
height = 0.655147
inner_length = 1.44759
inner_width = 1.44759
inner_fillet = 0.13103

# Step 1: Sketch outer square with rounded corners and immediately extrude
mold = (
    cq.Workplane("XY")
    .rect(outer_length, outer_width)
    .fillet(outer_fillet)
    .extrude(height)
)

# Step 2: On top face, sketch inner square with filleted corners, cut down through body
final_mold = (
    mold.faces("+Z").workplane(centerOption="CenterOfMass")
    .rect(inner_length, inner_width)
    .fillet(inner_fillet)
    .cutBlind(-height)
)

# Step 3: Translate so vertical center is at z=0
final_mold = final_mold.translate((0, 0, height / 2))

# Export as STL
final_mold.val().exportStl("Const.stl")