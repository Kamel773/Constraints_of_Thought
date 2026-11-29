import cadquery as cq
# Define the pentagon-like profile vertices
length = 0.725228
height = 0.103604
quarter = length / 4
half = length / 2
offset = 0.0155
vertices = [
    (0, 0),
    (length, 0),
    (0.932436, quarter + offset),
    (1.05676, half),
    (0.932436, length - (quarter + offset)),
    (length, length),
    (0, length)
]
# Create the closed wire profile
wp = cq.Workplane("XY")
profile = wp.moveTo(*vertices[0])
for pt in vertices[1:]:
    profile = profile.lineTo(*pt)
profile = profile.close()
# Extrude the profile
solid = profile.extrude(height)
# Apply translation and rotation for proper orientation
# Example: rotate 90 deg about X, then move so bottom face at z=0
solid = solid.rotate((0,0,0), (1,0,0), 90).translate((0,0,0))
result = solid
result.val().exportStl("MCTS_with_Const.stl")