import cadquery as cq

# Parameters (all in meters)
base_width = 0.767871  # bottom width (Y direction)
top_width = 1.04978    # top width (Y direction)
height = 0.576632      # trapezoid height (Z direction)
length = 0.012814      # extrusion length (X direction)

# Step 1: Create 2D trapezoid profile in YZ plane, centered at origin
y0 = -base_width / 2   # base left
y1 = base_width / 2    # base right
y2 = -top_width / 2    # top left
y3 = top_width / 2     # top right
z0 = -height / 2       # bottom (centered)
z1 = height / 2        # top (centered)

# Define the 2D points for the trapezoid in counter-clockwise order
points = [
    (y0, z0),  # bottom left
    (y1, z0),  # bottom right
    (y3, z1),  # top right
    (y2, z1)   # top left
]

# Step 2: Make 2D wire
trapezoid_2d = cq.Workplane("YZ").polyline(points).close()

# Step 3: Extrude along X (length direction), centered on X axis
trapezoid_3d = trapezoid_2d.extrude(length, both=True)

# Step 4: (Optional) Rotation or translation can be added here if needed.
# For example, rotate so that 'length' is along X, already default in above.
# Centered at origin.

# Step 5: Export to STL
trapezoid_3d.val().exportStl("CoT.stl")
