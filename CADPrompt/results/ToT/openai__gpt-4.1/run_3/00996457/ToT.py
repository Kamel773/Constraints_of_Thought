import cadquery as cq

# Parameters
d = 0.260308  # offset between centers
r_big = 0.489821
r_small = 0.319623
extrude_height = 0.006808

# Start a 2D workplane
result = (
    cq.Workplane("XY")
    # Draw the two large circles
    .moveTo(-d / 2, 0)
    .circle(r_big)
    .moveTo(d, 0)
    .circle(r_big)
    # Cut the two small circles (holes)
    .moveTo(-d, 0)
    .circle(r_small)
    .moveTo(d, 0)
    .circle(r_small)
    .consolidateWires()
    .extrude(extrude_height)
)

# Export to STL
result.val().exportStl("ToT.stl")