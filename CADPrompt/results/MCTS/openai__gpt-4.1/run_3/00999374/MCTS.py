import cadquery as cq
import math

# Step 1: Sketch an irregular rhombus using the given four points on the XY plane
rhombus_pts = [
    (-0.215997, -0.071707),
    (0.283196/2 - 0.086266, -0.571139/2 + 0.128415),
    (0.283196/2 + 0.154673, 0.571139/2 - 0.103869),
    (0.283196/3 - 0.094331, 0.571139 - 0.45031)
]

# Compute the Z coordinates (all zero for the sketch)
rhombus_pts_3d = [(x, y) for (x, y) in rhombus_pts]

# Create the 2D sketch
rhombus_wire = cq.Workplane("XY").polyline(rhombus_pts_3d).close()

# Step 2: Extrude the rhombus upward by 0.493701 units to form the main body
extrude_height = 0.493701
main_body = rhombus_wire.extrude(extrude_height)

# Step 3: Create a rectangular prism (the "handle") with the specified dimensions
prism_length = 0.1323   # X
prism_width  = 0.78659  # Y
prism_height = 0.203642 # Z
prism = cq.Workplane("XY").box(prism_length, prism_width, prism_height, centered=(True, True, True))

# Rotate prism by -41.7 degrees around the Z axis
theta_deg = -41.7
prism = prism.rotate((0,0,0), (0,0,1), theta_deg)

# Move the prism to the required position (attach to main body)
prism = prism.translate((0.223543, -0.361526, 0.301748))

# Union the handle (prism) with the main body
shovel_excavator = main_body.union(prism)

# Export result
shovel_excavator.val().exportStl("MCTS.stl")