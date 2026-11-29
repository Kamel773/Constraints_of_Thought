import cadquery as cq
length = 0.725228
height = 0.103604
offset = 0.0155
quarter = length / 4
half = length / 2
vertices = [
    (0, 0),
    (length, 0),
    (0.932436, quarter + offset),
    (1.05676, half),
    (0.932436, length - (quarter + offset)),
    (length, length),
    (0, length)
]
wp = cq.Workplane("XY")
profile = wp.moveTo(*vertices[0])
for pt in vertices[1:]:
    profile = profile.lineTo(*pt)
profile = profile.close()
solid = profile.extrude(height)
# Compute translation so bottom face is at z=0 after rotation
# After rotation, profile lies in XZ plane, so extrude is along Y
# We rotate 90 deg about X to make height in Z direction
solid = solid.rotate((0,0,0), (1,0,0), 90)
# After rotation, the solid's bottom is at y=0, but extends from z=0..height
# We need to translate solid so its bottom face is at z=0 (already the case), so no translation needed
result = solid
result.val().exportStl("MCTS_with_Const.stl")
