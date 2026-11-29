import cadquery as cq

# Parameters
square_size = 1.5
thickness = 0.09375
triangle_leg_bottom = 1.125
triangle_leg_right = 1.3125

# 1. Sketch the square on the XY plane, corner at (0,0)
square = (
    cq.Workplane("XY")
    .rect(square_size, square_size, centered=False)
    .extrude(thickness)
)

# 2. Define the triangle to cut from the bottom-right corner
# The square spans from (0,0) to (1.5,1.5)
# Right angle at (1.5, 0)
#   - one leg: left along X: (1.5, 0) to (1.5 - 1.125, 0) = (0.375, 0)
#   - other leg: up along Y: (1.5, 0) to (1.5, 0 + 1.3125) = (1.5, 1.3125)
triangle_pts = [
    (1.5, 0),
    (0.375, 0),
    (1.5, 1.3125),
    (1.5, 0)  # Close the loop
]

# 3. Cut the triangle from the extruded square
# The issue was centerOption='min' -- valid options are 'center', 'CenterOfBoundBox', or 'CenterOfMass'. Omit centerOption to default to working at face center.
result = (
    square
    .faces('>Z')  # Select top face
    .workplane()  # Defaults to face center
    .polyline(triangle_pts)
    .close()
    .cutBlind(-thickness)
)

# Export the result as STL
result.val().exportStl("MCTS.stl")