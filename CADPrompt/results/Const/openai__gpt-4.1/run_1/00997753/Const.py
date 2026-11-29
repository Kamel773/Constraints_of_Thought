import cadquery as cq

# Parameters
outer_length = 1.5
outer_width = 1.5
outer_fillet = 0.157235
extrude_height = 0.655147
inner_length = 1.44759
inner_width = 1.44759
inner_fillet = 0.13103

# Step 1: Sketch outer square with rounded corners
result = (
    cq.Workplane("XY")
    .rect(outer_length, outer_width)
    .extrude(extrude_height)
    .edges('|Z')
    .fillet(outer_fillet)
)

# Step 2: On the top face, sketch inner rounded square (centered)
# Create a wire with filleted corners
inner_profile = (
    cq.Workplane("XY")
    .rect(inner_length, inner_width)
    .vertices()
    .fillet(inner_fillet)
)
# Cut the inner profile from the top face
result = (
    result.faces("+Z")
    .workplane(centerOption="CenterOfBoundBox")
    .center(0, 0)
    .placeSketch(inner_profile)
    .cutBlind(-extrude_height)
)

# Step 3: Translate the object so it's centered about the XY plane
result = result.translate((0, 0, extrude_height / 2))

# Export as STL
result.val().exportStl("Const.stl")