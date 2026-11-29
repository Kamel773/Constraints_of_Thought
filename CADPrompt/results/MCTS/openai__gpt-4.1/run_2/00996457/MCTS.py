import cadquery as cq

# Parameters
large_radius = 0.489821
small_radius = 0.319623
offset = 0.260308
extrude_height = 0.006808

# Centers for the circles
center1 = (-offset/2, 0)
center2 = (offset/2, 0)

# Start a 2D workplane
result = (
    cq.Workplane("XY")
    # Draw two large overlapping circles
    .center(*center1).circle(large_radius)
    .center(center2[0] - center1[0], center2[1] - center1[1]).circle(large_radius)
    # Cut two smaller circles at the same centers
    .center(-center2[0] + center1[0], -center2[1] + center1[1]).circle(small_radius)
    .center(center2[0] - center1[0], center2[1] - center1[1]).circle(small_radius)
    .extrude(extrude_height)
)

# Export the object to STL
result.val().exportStl("MCTS.stl")