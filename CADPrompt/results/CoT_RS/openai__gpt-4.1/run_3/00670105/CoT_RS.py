import cadquery as cq

# Dimensions
rect_height = 0.2727275
rect_length = 0.477273
tri_base = 0.204545
prism_width = 0.75

# Calculate coordinates for pentagon points
# Rectangle base: centered at (0,0), width along x, height along y
# Triangle top: centered on top of rectangle

# Rectangle corners
left_x = -rect_length / 2
right_x = rect_length / 2
bottom_y = 0
rect_top_y = rect_height

# Triangle top base (centered on rectangle)
tri_base_left_x = -tri_base / 2
tri_base_right_x = tri_base / 2
tri_base_y = rect_top_y

# Triangle apex
apex_x = 0
# The height of the triangle (so the pentagon is 'pointy') can be (for a 'natural' pentagon) set so the side edges go from rectangle top corners to the triangle's apex
# Let's calculate the apex height by forming two lines from the rectangle top corners to the triangle apex
# We'll just extend to make the pentagon look regular-ish, e.g., let the apex_y = rect_top_y + (rect_length - tri_base)/2 for a visually balanced pentagon
apex_y = rect_top_y + (rect_length - tri_base)/2

# Define pentagon points (clockwise, starting from bottom-left)
pts = [
    (left_x, bottom_y),           # Bottom-left
    (right_x, bottom_y),          # Bottom-right
    (right_x, rect_top_y),        # Top-right of rectangle
    (tri_base_right_x, tri_base_y), # Right base of top triangle
    (apex_x, apex_y),             # Apex
    (tri_base_left_x, tri_base_y),  # Left base of top triangle
    (left_x, rect_top_y)          # Top-left of rectangle
]

# Create pentagonal prism
pent_prism = (
    cq.Workplane("XY")
    .polyline(pts)
    .close()
    .extrude(prism_width)
)

pent_prism.val().exportStl("CoT_RS.stl")
