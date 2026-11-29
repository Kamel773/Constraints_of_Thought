import cadquery as cq

# Parameters
base = 0.75        # Length along X (base of triangle)
height = 0.75      # Length along Z (height of triangle)
thickness = 0.03   # Extrusion thickness along Y

# 1. Sketch the right triangle on the ZX plane (origin at (0, 0, 0))
triangle_points = [
    (0, 0),                   # Right angle corner at origin
    (base, 0),                # Base along X
    (0, height),              # Height along Z
]

result = (
    cq.Workplane('ZX')
    .polyline(triangle_points)
    .close()
    .extrude(thickness, both=False) # 2. Extrude along default positive direction (Y)
    .translate((0, -thickness/2, 0)) # 3. Center along Y
)

# Export as STL
result.val().exportStl("MCTS.stl")