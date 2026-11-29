import cadquery as cq
large_radius = 0.489821
small_radius = 0.319623
offset = 0.260308
extrude_height = 0.006808
wp = cq.Workplane("XY")
# Draw two large overlapping circles and immediately extrude
profile = (
    wp
    .moveTo(-offset/2, 0).circle(large_radius)
    .moveTo(offset, 0).circle(large_radius)
    .extrude(extrude_height)
)
# Draw the two smaller circles for cutouts, extrude to same height
cutouts = (
    cq.Workplane("XY")
    .moveTo(-offset/2, 0).circle(small_radius)
    .moveTo(offset, 0).circle(small_radius)
    .extrude(extrude_height)
)
# Subtract the smaller cylinders from the main 3D profile
final_profile = profile.cut(cutouts)
# Export as STL
final_profile.val().exportStl("MCTS_with_CoT.stl")