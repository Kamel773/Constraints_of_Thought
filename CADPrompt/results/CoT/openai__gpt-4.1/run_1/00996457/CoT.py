import cadquery as cq

# Parameters
d = 0.260308  # center-to-center offset
r_large = 0.489821
r_small = 0.319623
extrude_height = 0.006808

# Start a 2D workplane
result = (
    cq.Workplane("XY")
    # Draw two large overlapping circles
    .circle(r_large).center(d, 0).circle(r_large)
    # Move back to first center
    .center(-d, 0)
    # Draw the two smaller circles as cutouts
    .circle(r_small).center(d, 0).circle(r_small)
    # Create a face from the combined wires
    .consolidateWires()
    .extrude(extrude_height)
)

# Export as STL
result.val().exportStl("CoT.stl")
