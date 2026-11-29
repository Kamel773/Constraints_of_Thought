import cadquery as cq

# Parameters
d_large = 0.489821 * 2  # Diameter of large circles
r_large = 0.489821
r_small = 0.319623
center_offset = 0.260308
extrude_height = 0.006808

# Sketch base workplane
result = (
    cq.Workplane("XY")
    # Draw two large overlapping circles
    .moveTo(-center_offset/2, 0)
    .circle(r_large)
    .moveTo(center_offset, 0)
    .circle(r_large)
    # Draw two smaller circles for cutouts
    .moveTo(-center_offset, 0)
    .circle(r_small)
    .moveTo(center_offset, 0)
    .circle(r_small)
    # Make a single face with holes
    .consolidateWires()
    .extrude(extrude_height)
)

result.val().exportStl("ToT.stl")