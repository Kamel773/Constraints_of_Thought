import cadquery as cq

# Define dimensions
height = 0.103604
length = 0.725228
# Compute repeated values
quarter = length / 4
half = length / 2
extra = 0.0155

y1 = quarter + extra

y2 = length - y1

# Define pentagon-like vertices (in order, closed)
vertices = [
    (0, 0),
    (length, 0),
    (0.932436, y1),
    (1.05676, half),
    (0.932436, y2),
    (length, length),
    (0, length)
]

# Sketch closed polyline
pentagon_wire = (
    cq.Workplane("XY")
    .polyline(vertices)
    .close()
)

# Extrude to specified height
pentagon_solid = pentagon_wire.extrude(height)

# Centering translation: 
# The shape's bounding box (in X and Y) is from min_x=0 to max_x=1.05676, min_y=0 to max_y=length
center_x = (0 + 1.05676) / 2
center_y = length / 2
# Translate so that the solid is centered at (0,0) in XY
centered = pentagon_solid.translate((-center_x, -center_y, 0))

# Export as STL
centered.val().exportStl("MCTS.stl")