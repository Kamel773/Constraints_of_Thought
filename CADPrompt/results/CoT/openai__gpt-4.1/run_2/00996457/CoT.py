import cadquery as cq

# Parameters
total_height = 0.006808
large_radius = 0.489821
offset = 0.260308
small_radius = 0.319623

# Centers of the circles
center1 = (-offset/2, 0)
center2 = (offset/2, 0)

# Create the base shape by drawing the first large circle, then the second, union them, and extrude
base = (
    cq.Workplane("XY")
    .moveTo(*center1).circle(large_radius)
    .moveTo(*center2).circle(large_radius)
    .union()
    .extrude(total_height)
)

# Create the cutouts by drawing the first small circle, then the second, union them, and extrude
cutout = (
    cq.Workplane("XY")
    .moveTo(*center1).circle(small_radius)
    .moveTo(*center2).circle(small_radius)
    .union()
    .extrude(total_height)
)

# Subtract cutouts from base
result = base.cut(cutout)

# Export the result as STL
result.val().exportStl("CoT.stl")
