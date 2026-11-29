import cadquery as cq

# Parameters
large_radius = 0.489821
small_radius = 0.319623
offset_x = 0.260308
height = 0.006808

# Centers of circles
center1 = (-(offset_x/2), 0)
center2 = ((offset_x/2), 0)

# Begin sketch
wp = cq.Workplane('XY')
# Add the two large circles
profile = (
    wp.moveTo(*center1).circle(large_radius)
      .moveTo(*center2).circle(large_radius)
)
# Cut the two small circles
profile = (
    profile.moveTo(*center1).circle(small_radius)
      .moveTo(*center2).circle(small_radius)
      .extrude(height)
)

result = profile
result.val().exportStl("MCTS_with_Const.stl")