import cadquery as cq

# Start a new workplane
result = (
    cq.Workplane("XY")
    .moveTo(0, 0)
    # Step 1: Draw the short horizontal base of the L
    .lineTo(0.024896, 0)
    # Step 2: Draw spline curve for the vertical section
    # Let's define a spline with gentle curvature upward,
    # using two control points and an endpoint
    .spline(
        [
            (0.035, 0.25),   # control point (slightly forward and up)
            (0.010, 0.50),   # control point (slightly back and up)
            (0.0, 0.752339)  # endpoint at height
        ]
    )
    # Step 3: Continue the vertical section with a straight line upward
    .lineTo(0.0, 0.852339)  # add 0.1 units of straight vertical
    # Close the shape (return to origin)
    .close()
    # Extrude to make it 3D
    .extrude(0.018672)
)

# Export as STL
result.val().exportStl("MCTS.stl")