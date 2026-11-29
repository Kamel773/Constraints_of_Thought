import cadquery as cq

# Parameters (all in meters)
base_width = 0.767871
# Bottom width of the trapezoid
top_width = 1.04978   # Top width of the trapezoid
height = 0.576632     # Height of the trapezoid (Y direction)
length = 0.012814     # Length of the trapezoid (extrusion along Z)

# Trapezoid vertices (centered at origin on XY-plane)
# Ordering: bottom-left, bottom-right, top-right, top-left
bl = (-base_width/2, -height/2)
br = ( base_width/2, -height/2)
tr = ( top_width/2,  height/2)
tl = (-top_width/2,  height/2)

# 1. Sketch centered isosceles trapezoid on XY plane
trapezoid = (
    cq.Workplane("XY")
    .polyline([bl, br, tr, tl])
    .close()
)

# 2. Extrude symmetrically along Z to given length
solid = trapezoid.extrude(length, both=True)

# 3. Rotate the extruded trapezoid for specified orientation
# (No specific degrees given; assuming 'proper orientation' means aligning with modeling axes)
# If a specific rotation is required, insert the angle and axis here. We'll skip rotation unless details are provided.

# Export to STL
solid.val().exportStl("MCTS.stl")