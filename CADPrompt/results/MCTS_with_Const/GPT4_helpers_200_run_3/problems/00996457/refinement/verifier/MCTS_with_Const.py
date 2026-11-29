import cadquery as cq

large_radius = 0.489821
small_radius = 0.319623
offset_x = 0.260308
height = 0.006808

center1 = (-(offset_x/2), 0)
center2 = ((offset_x/2), 0)

wp = cq.Workplane('XY')
# Draw the two large circles and make a face by connecting them
profile = wp.moveTo(*center1).circle(large_radius).moveTo(*center2).circle(large_radius)
# Use each() instead of trying to consolidate wires and close (which is for open wires)
faces = profile.faces()

# Select all faces (should be a single face) and extrude
solid = faces.extrude(height)

# Cut two small holes
holes = (
    cq.Workplane('XY')
      .moveTo(*center1).circle(small_radius)
      .moveTo(*center2).circle(small_radius)
      .extrude(height)
)

result = solid.cut(holes)
result.val().exportStl("MCTS_with_Const.stl")