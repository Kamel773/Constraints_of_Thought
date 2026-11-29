import cadquery as cq
import math

# Step 1: Sketch an irregular rhombus
rhombus_points = [
    (-0.215997, -0.071707),
    (0.055332, -0.1271545),
    (0.296271, 0.1827005),
    (0.000731, 0.120829)
]

# Begin the sketch on the XY plane
rhombus_wire = (
    cq.Workplane('XY')
    .polyline(rhombus_points)
    .close()
)

# Step 2: Extrude the rhombus to create the main body
main_body = rhombus_wire.extrude(0.493701)

# Step 3: Create rectangular prism (the "handle" or extension)
prism_length = 0.78659     # Y dimension (will be rotated)
prism_width  = 0.1323      # X dimension
prism_height = 0.203642    # Z dimension

# Create the prism centered at origin
prism = (
    cq.Workplane('XY')
    .box(prism_width, prism_length, prism_height, centered=(True, True, True))
)

# Rotate prism by -41.7 deg around Z
prism = prism.rotate((0,0,0), (0,0,1), -41.7)

# Translate to the given position
prism = prism.translate((0.223543, -0.361526, 0.301748))

# Combine main body and prism
final_model = main_body.union(prism)

# Export as STL
final_model.val().exportStl("MCTS.stl")