import cadquery as cq

# Plate dimensions
length = 1.16102
width = 0.0729
height = 1.5

# Hole parameters
dia = 0.072899
radius = dia / 2.0

# Hole positions (from edges)
left_edge_dist = 0.252909
right_edge_dist = 0.127776
top_edge_dist = 0.595655

# The rectangle is centered on the XY plane, so we need to compute coordinates relative to its center
# X: left edge is at -length/2, right edge at +length/2
# Y: top edge is at +width/2, bottom edge at -width/2

# Left hole X position
x_left = -length/2 + left_edge_dist
# Right hole X position
x_right = length/2 - right_edge_dist
# Both holes Y position (from top edge downward)
y_pos = width/2 - top_edge_dist

# Build the plate
result = (
    cq.Workplane("XY")
    .rect(length, width)
    .extrude(height)
)

# Select the top face (highest Z)
top_face = result.faces("<Z")

# Cut the two holes
result = (
    top_face.workplane()
    .pushPoints([(x_left, y_pos), (x_right, y_pos)])
    .hole(dia)
)

# Export to STL
result.val().exportStl("MCTS.stl")