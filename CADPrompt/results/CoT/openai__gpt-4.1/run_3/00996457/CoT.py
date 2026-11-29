import cadquery as cq

# Parameters
gap = 0.260308
r_large = 0.489821
r_small = 0.319623
extrude_height = 0.006808

# Centers of circles
center1 = (-(gap/2), 0)
center2 = (gap/2, 0)

# Create main face (two large circles merged)
main_face = (
    cq.Workplane("XY")
    .moveTo(*center1).circle(r_large)
    .moveTo(*center2).circle(r_large)
)

# Fuse the two large circles by using .union() on two distinct solids,
# so split into separate objects and combine
main_face = main_face.combine()  # This fuses wires into a single face if possible

# Create cutout with two small circles
cutout = (
    cq.Workplane("XY")
    .moveTo(*center1).circle(r_small)
    .moveTo(*center2).circle(r_small)
)

# Fuse the small circles into one face
cutout = cutout.combine()

# Cut the small circles, extrude, and export
result = (
    main_face
    .cut(cutout)
    .extrude(extrude_height)
)

result.val().exportStl("CoT.stl")
