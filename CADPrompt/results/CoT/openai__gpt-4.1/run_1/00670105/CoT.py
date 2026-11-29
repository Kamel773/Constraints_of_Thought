import cadquery as cq

# Dimensions
rect_height = 0.2727275   # Height of the rectangle (lower part)
rect_length = 0.477273    # Length (width) of the rectangle (bottom side)
tri_base = 0.204545       # Base length of the triangle (top side)
prism_thickness = 0.75    # Width to extrude (prism thickness)

# Calculate y-coordinates
# Place the bottom of the pentagon at y=0 for simplicity
rect_y0 = 0
rect_y1 = rect_y0 + rect_height  # Top of the rectangle

# X coordinates for the rectangle
rect_x0 = -rect_length/2
rect_x1 = rect_length/2

# X coordinates for the triangle base (centered on x-axis)
tri_x0 = -tri_base/2
tri_x1 = tri_base/2

# Y coordinate for the triangle apex (above the rectangle)
# The triangle sits on top of the rectangle, so its base is at rect_y1
# We'll set the apex at some height above. For a regular pentagon, the apex would be vertically above the center.
# But since the triangle's base is shorter, we place it centered over the rectangle.
# We'll calculate the apex y by keeping the sides equal (isosceles triangle).
# Let's solve for the height of the triangle using Pythagoras:
# Side length of the triangle = sqrt((rect_length/2 - tri_base/2)^2 + (apex_y - rect_y1)^2)
# For a "nice" pentagon, let's make the two triangle sides the same as the rectangle sides:
# Let h be the height of the triangle:
# side = sqrt((rect_length/2 - tri_base/2)^2 + h^2)
# Let's use height = rect_height / 2 as a reasonable estimate
tri_height = rect_height / 2
tri_apex_y = rect_y1 + tri_height

# Define the pentagon points (ordered):
# 1. Bottom left
# 2. Bottom right
# 3. Top right (rectangle)
# 4. Triangle right base
# 5. Triangle apex
# 6. Triangle left base
# 7. Top left (rectangle)
# But shape is simple: rectangle bottom, rectangle top (wider), triangle base (centered), apex

pts = [
    (rect_x0, rect_y0),                  # Bottom left
    (rect_x1, rect_y0),                  # Bottom right
    (rect_x1, rect_y1),                  # Top right (rectangle)
    (tri_x1, rect_y1),                   # Triangle base right
    (0, tri_apex_y),                     # Triangle apex (top center)
    (tri_x0, rect_y1),                   # Triangle base left
    (rect_x0, rect_y1),                  # Top left (rectangle)
]

# Make the 2D pentagon and extrude
result = (
    cq.Workplane("XY")
    .polyline(pts)
    .close()
    .extrude(prism_thickness)
)

# Export to STL
result.val().exportStl("CoT.stl")