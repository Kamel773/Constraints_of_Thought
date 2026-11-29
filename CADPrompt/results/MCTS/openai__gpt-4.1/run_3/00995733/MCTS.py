import cadquery as cq

# Start a 2D sketch
sketch = (
    cq.Workplane("XY")
    # 1. Draw the horizontal base of the L
    .moveTo(0, 0)
    .lineTo(0.024896, 0)
    # 2. Draw the upward spline curve for the vertical section
    # We'll approximate the spline with 3 control points to get a gentle curve
    .spline([  
        (0.030, 0.20),   # First control point, slight curve
        (0.020, 0.50),   # Second control point, begin straightening
        (0.010, 0.752339) # End point at full vertical length
    ])
    # 3. Draw a straight vertical line to extend the vertical section
    .lineTo(0.010, 0.852339) # Extend by 0.1 units vertically from end of spline
    # Close the L shape by drawing lines back to the start, forming a thin profile
    .lineTo(0, 0.852339)
    .lineTo(0, 0)
    .close()
)

# Extrude the L-shape profile to the desired thickness
result = sketch.extrude(0.018672)

# Export as STL
result.val().exportStl("MCTS.stl")