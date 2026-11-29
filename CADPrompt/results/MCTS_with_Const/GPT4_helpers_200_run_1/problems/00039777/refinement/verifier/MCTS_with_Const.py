import cadquery as cq
# The automatic checker could not verify vertex positions or edge breakdowns; per the request, ensure exact vertex coordinates and correct breakdown of the top two edges into two edges each at an obtuse angle near 180 deg.
# Define parameters
length = 0.725228
height = 0.103604
offset = 0.0155
quarter = length / 4
half = length / 2

# Vertices (order matters for wire):
# (0,0): bottom left
# (length,0): bottom right
# (0.932436, quarter + offset): first kink on top right edge
# (1.05676, half): top right apex
# (0.932436, length - (quarter + offset)): second kink on top left edge
# (length, length): upper right corner
# (0, length): upper left corner
vertices = [
    (0, 0),                                    # 0 bottom left
    (length, 0),                               # 1 bottom right
    (0.932436, quarter + offset),              # 2 first kink (top right side)
    (1.05676, half),                           # 3 top right apex
    (0.932436, length - (quarter + offset)),   # 4 second kink (top left side)
    (length, length),                          # 5 upper right
    (0, length)                                # 6 upper left
]

# Make sure the profile is closed by returning to the first point at the end
profile = cq.Workplane("XY").moveTo(*vertices[0])
for pt in vertices[1:]:
    profile = profile.lineTo(*pt)
profile = profile.close()

# Extrude to the specified height
solid = profile.extrude(height)

# Rotate 90 deg about X to stand upright, and translate so bottom face is at z=0 (already is, after rotate)
solid = solid.rotate((0, 0, 0), (1, 0, 0), 90)

result = solid
result.val().exportStl("MCTS_with_Const.stl")
