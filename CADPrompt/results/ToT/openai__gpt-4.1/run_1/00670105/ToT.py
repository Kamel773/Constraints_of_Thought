import cadquery as cq

# Dimensions
total_width = 0.75             # Extrusion width
rect_height = 0.2727275        # Height of rectangular part
rect_length = 0.477273         # Length (width) of rectangular part
tri_base = 0.204545            # Base of triangle (top of pentagon)

# Calculate points for the 2D pentagon profile
# Place the bottom edge at y=0, centered on x=0
y0 = 0
y1 = rect_height

# Bottom corners
x_left = -rect_length / 2
x_right = rect_length / 2

# Top triangle base corners (on top of rectangle)
x_tri_left = -tri_base / 2
x_tri_right = tri_base / 2
y_tri_base = rect_height

# Triangle apex, centered. Let the triangle height be h_tri.
# We'll make it isosceles. Let's estimate a reasonable height for the triangle (say, equal to half the rectangle height)
h_tri = rect_height / 2
x_apex = 0
y_apex = rect_height + h_tri

# Define the pentagon points in order (clockwise)
pts = [
    (x_left, y0),                  # Bottom left
    (x_right, y0),                 # Bottom right
    (x_tri_right, y1),             # Rectangle top right (start of triangle base)
    (x_apex, y_apex),              # Triangle apex
    (x_tri_left, y1)               # Rectangle top left (end of triangle base)
]

# Create the 2D profile
pent_profile = cq.Workplane('XY').polyline(pts).close()

# Extrude to make the prism
pent_prism = pent_profile.extrude(total_width)

# Save to STL
pent_prism.val().exportStl("ToT.stl")