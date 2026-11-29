import cadquery as cq

# Dimensions in meters
base_width = 0.767871      # Bottom width
top_width = 1.04978       # Top width
height = 0.576632         # Height (vertical)
length = 0.012814         # Depth of the trapezoid

# Compute the coordinates of the trapezoid vertices (2D profile)
# Centered at the origin
x1 = -base_width / 2
x2 = base_width / 2
x3 = top_width / 2
x4 = -top_width / 2
y_base = -height / 2
y_top = height / 2

# 2D points: bottom left, bottom right, top right, top left
points = [
    (x1, y_base),    # Bottom left
    (x2, y_base),    # Bottom right
    (x3, y_top),     # Top right
    (x4, y_top)      # Top left
]

# Create the 2D profile and extrude
result = (
    cq.Workplane("XY")
    .polyline(points)
    .close()
    .extrude(length, both=True)  # Extrude symmetrically about the origin
)

# If rotation or translation is needed, apply here. Example:
# result = result.rotate((0,0,0), (1,0,0), 90)  # Example rotation about X axis
# result = result.translate((dx, dy, dz))       # Example translation

# Save to STL
result.val().exportStl("CoT_RS.stl")
