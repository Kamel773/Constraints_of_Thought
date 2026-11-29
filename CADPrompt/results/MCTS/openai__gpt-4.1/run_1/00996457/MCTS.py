import cadquery as cq

# Parameters
large_radius = 0.489821
small_radius = 0.319623
offset = 0.260308
extrude_height = 0.006808

# Centers of the two sets of circles
center1 = (-offset / 2, 0)
center2 = (offset / 2, 0)

# Start with a workplane
result = (
    cq.Workplane("XY")
    # Draw the two large overlapping circles
    .moveTo(*center1).circle(large_radius)
    .moveTo(*center2).circle(large_radius)
    # Draw the two smaller circles for cutouts
    .moveTo(*center1).circle(small_radius)
    .moveTo(*center2).circle(small_radius)
    # Cut the two smaller circles from the overlapping large circles
    .extrude(extrude_height)
)

# Export as STL
result.val().exportStl("MCTS.stl")