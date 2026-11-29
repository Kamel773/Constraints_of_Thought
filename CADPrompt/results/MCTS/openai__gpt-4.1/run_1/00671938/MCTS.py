import cadquery as cq

# Parameters
height = 0.75
radius = 0.419231 / 2  # 0.209615
center1 = (-0.09259, -0.022198)
center2 = (0.082574, 0.01872)
z_center = height / 2

# 1. Sketch two overlapping circles on the XY plane
sketch = (
    cq.Workplane("XY")
    .moveTo(*center1)
    .circle(radius)
    .moveTo(*center2)
    .circle(radius)
)

# 2. Extrude the sketch to the specified height
solid = sketch.extrude(height)

# 3. Position the resulting solid so that the centers of the cylinders are at the desired Z (height/2)
# (The extrusion by default starts at z=0, so the center is at z=height/2. No translation needed in Z.)
# The XY positions are already correctly set by the circles' centers in the sketch.

# Export as STL
solid.val().exportStl("MCTS.stl")