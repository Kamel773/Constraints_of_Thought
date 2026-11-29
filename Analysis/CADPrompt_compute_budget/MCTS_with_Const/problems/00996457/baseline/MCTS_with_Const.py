import cadquery as cq

# Parameters
large_radius = 0.489821
small_radius = 0.319623
offset_x = 0.260308
extrude_height = 0.006808

# Centers of the circles
center1 = (-offset_x/2, 0)
center2 = (offset_x/2, 0)

# Start sketch
wp = cq.Workplane('XY')

# Draw two large overlapping circles
profile = (
    wp.circle(large_radius).moveTo(center2[0], center2[1]).circle(large_radius)
)

# Add two smaller circles for holes (cutouts) at the same centers
profile = (
    profile.moveTo(center1[0], center1[1]).circle(small_radius, forConstruction=False)
    .moveTo(center2[0], center2[1]).circle(small_radius, forConstruction=False)
)

# Extrude with holes (the overlapping smaller circles create cutouts)
result = profile.extrude(extrude_height)

result.val().exportStl("MCTS_with_Const.stl")