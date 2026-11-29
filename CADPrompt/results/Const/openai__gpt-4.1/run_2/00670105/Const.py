import cadquery as cq

# Step 1: Define extrusion width
extrude_width = 0.75

# Step 2: Define rectangle base dimensions
rect_base_width = 0.477273
rect_base_height = 0.2727275

# Step 3: Rectangle bottom at y=0
rect_base_x0 = -rect_base_width/2
rect_base_x1 = rect_base_width/2
rect_base_y0 = 0
rect_base_y1 = rect_base_height

# Step 4: Triangle base
tri_base_length = 0.204545
tri_base_y = rect_base_height
tri_base_x0 = -tri_base_length/2
tri_base_x1 = tri_base_length/2

# Step 5: Triangle apex directly above center, create a visually reasonable height
# Let's make the triangle height similar to its base length for a natural pentagon
tri_height = tri_base_length * 0.85  # arbitrary but proportional, can be tuned
apex_x = 0
apex_y = tri_base_y + tri_height

# Step 6: Build the pentagon profile as a closed wire
# Start from bottom left corner, move CCW
pts = [
    (rect_base_x0, rect_base_y0),  # bottom left
    (rect_base_x1, rect_base_y0),  # bottom right
    (rect_base_x1, rect_base_y1),  # top right of rectangle
    (tri_base_x1, tri_base_y),     # right base of triangle
    (apex_x, apex_y),              # triangle apex
    (tri_base_x0, tri_base_y),     # left base of triangle
    (rect_base_x0, rect_base_y1),  # top left of rectangle
    (rect_base_x0, rect_base_y0),  # close the profile
]

pent_profile = cq.Workplane("XY").polyline(pts).close()

# Step 7: Extrude to create the prism (along Z)
prism = pent_profile.extrude(extrude_width)

# Export as STL
prism.val().exportStl("Const.stl")