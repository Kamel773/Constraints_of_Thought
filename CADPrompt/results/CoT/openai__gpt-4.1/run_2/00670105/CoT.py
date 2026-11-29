import cadquery as cq

# Dimensions
rect_width = 0.477273  # rectangle base width
rect_height = 0.2727275  # rectangle height
tri_base = 0.204545  # triangle base (top of pentagon)
prism_width = 0.75  # extrusion depth

# Calculate x positions for rectangle base
x_left = -rect_width / 2
x_right = rect_width / 2

# y positions
y_bottom = 0
y_rect_top = rect_height

# Triangle top (pentagon apex)
y_top = rect_height + (tri_base / 2)  # make the triangle isosceles

# Calculate x positions for triangle base (must be centered)
tri_x_left = -tri_base / 2
tri_x_right = tri_base / 2

# Define the pentagon's vertices in order (start from bottom left, go CCW)
pnts = [
    (x_left, y_bottom),                 # 1. Bottom left
    (x_right, y_bottom),                # 2. Bottom right
    (x_right, y_rect_top),              # 3. Rect top right
    (tri_x_right, y_rect_top),          # 4. Triangle base right
    (0, y_top),                         # 5. Apex
    (tri_x_left, y_rect_top),           # 6. Triangle base left
    (x_left, y_rect_top),               # 7. Rect top left
    (x_left, y_bottom)                  # Back to start to close
]

# Create the pentagonal wire
pent_wire = cq.Workplane("XY").polyline(pnts).close()

# Extrude to make the prism
pent_prism = pent_wire.extrude(prism_width)

# Export as STL
pent_prism.val().exportStl("CoT.stl")
