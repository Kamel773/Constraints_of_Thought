import cadquery as cq

# Step 1: Define the starting point for the L-shaped sketch
start_point = (0, 0)

# Step 2: Draw the horizontal section of the 'L'
horiz_end = (0.024896, 0)

# Step 3: Create a spline curve to begin the vertical section
# We'll use a spline from the end of the horizontal section, curving upwards
spline_points = [
    (0.03, 0.08),  # First control point for the curve
    (0.02, 0.2),   # Second control point for the curve
    (0.027, 0.3)   # Spline endpoint (start of straight vertical)
]
spline_end = spline_points[-1]

# Step 4: Extend the vertical section with a straight line
total_vertical_length = 0.752339
vert_end = (spline_end[0], total_vertical_length)

# Step 5: Close the L-shaped profile by returning to the origin
# We'll connect from the top of the vertical section back to the start

# Construct the wire step by step
profile = (
    cq.Workplane("XY")
    .moveTo(*start_point)
    .lineTo(*horiz_end)
    .spline(
        [
            (spline_points[0][0], spline_points[0][1]),
            (spline_points[1][0], spline_points[1][1]),
            (spline_points[2][0], spline_points[2][1])
        ]
    )
    .lineTo(*vert_end)
    .lineTo(start_point[0], vert_end[1])  # Connect horizontally back to x=0 at top
    .lineTo(*start_point)                 # Return to origin, closing the profile
)

# Step 6: Extrude the closed L-shaped sketch
solid = profile.close().extrude(0.018672)

# Export as STL
solid.val().exportStl("Const.stl")