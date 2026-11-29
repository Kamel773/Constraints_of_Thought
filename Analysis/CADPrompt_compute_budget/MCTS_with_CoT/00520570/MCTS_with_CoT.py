import cadquery as cq

# Parameters (all in meters)
base_width = 0.767871
# Width of the bottom base
top_width = 1.04978
# Width of the top base
height = 0.576632
# Height of the trapezoid
length = 0.012814
# Length to extrude (Z)

# Calculate points of the isosceles trapezoid centered at origin on XY plane
x0 = -base_width / 2
x1 = base_width / 2
x2 = top_width / 2
x3 = -top_width / 2
y0 = -height / 2
# Bottom base at y = -height/2
y1 = height / 2
# Top base at y = +height/2

# Define the 2D points in order (clockwise or counterclockwise)
pts = [
    (x0, y0),  # Left-bottom
    (x1, y0),  # Right-bottom
    (x2, y1),  # Right-top
    (x3, y1)   # Left-top
]

# Step 1: Create the 2D sketch of the isosceles trapezoid
sketch = cq.Workplane("XY").polyline(pts).close()

# Step 2: Extrude along Z axis to given length (centered: symmetric extrusion)
trapezoid = sketch.extrude(length, both=True)

# Step 3: Rotate for 'proper orientation'.
# (Since 'proper orientation' isn't numerically specified, we'll assume rotation of 90 deg about X to make the trapezoid upright along YZ, but feel free to adjust as needed)
# Here, we'll rotate 90 degrees about X so the length runs along Y axis.
trapezoid = trapezoid.rotate((0, 0, 0), (1, 0, 0), 90)

# Export to STL
trapezoid.val().exportStl("MCTS_with_CoT.stl")