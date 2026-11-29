import cadquery as cq

# Parameters
d = 0.260308  # Offset between centers along x-axis
r_large = 0.489821
r_small = 0.319623
extrude_height = 0.006808

# Sketch the two large overlapping circles
result = (
    cq.Workplane('XY')
    .moveTo(-d/2, 0)
    .circle(r_large)
    .moveTo(d, 0)  # Move relative to the last center
    .circle(r_large)
    # Cut out the two smaller circles at the same centers
    .moveTo(-d, 0)  # Back to the first center
    .circle(r_small)
    .moveTo(d, 0)
    .circle(r_small)
    .consolidateWires()  # Ensure wires are joined properly
    .extrude(extrude_height)
)

# Export as STL
result.val().exportStl("CoT_RS.stl")
