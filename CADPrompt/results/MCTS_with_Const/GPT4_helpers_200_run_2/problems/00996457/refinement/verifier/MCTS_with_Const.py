import cadquery as cq
large_radius = 0.489821
small_radius = 0.319623
offset = 0.260308
extrude_height = 0.006808
center1 = (-offset/2, 0)
center2 = (offset/2, 0)
wp = cq.Workplane('XY')
# Make two large circles
profile = wp.circle(large_radius).center(offset, 0).circle(large_radius)
# Make the face: Use .consolidateWires().close all wires and use .toPending().each(Face)
# Instead, select all outer wires and use .consolidateWires and .faces().
faces = profile.consolidateWires().faces()
face = faces
# Create holes
holes = (
    cq.Workplane('XY')
    .center(center1[0], center1[1]).circle(small_radius)
    .center(center2[0]-center1[0], center2[1]-center1[1]).circle(small_radius)
)
face_with_holes = face.cut(holes)
result = face_with_holes.extrude(extrude_height)
result.val().exportStl("MCTS_with_Const.stl")