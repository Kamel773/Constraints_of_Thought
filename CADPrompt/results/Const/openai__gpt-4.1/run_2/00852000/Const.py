import cadquery as cq

# Parameters
base_length = 0.830095
base_width = 0.830095
base_height = 0.1703531

cutout_length = 0.676879
cutout_width = 0.676879
cutout_depth = 0.105467

bottom_circle_dia = 0.327945
bottom_circle_height = 0.105467

corner_circle_dia = 0.25606
corner_circle_height = 0.094448

# 1. Create the square base
result = cq.Workplane("XY").rect(base_length, base_width).extrude(base_height)

# 2. Hollow out the inside with a centered square cut, NOT through all, just to depth
result = result.faces("+Z").workplane().center(0,0).rect(cutout_length, cutout_width).cutBlind(-cutout_depth)

# 3. Create a small circular feature at the bottom center, extruded up
result = result.faces("-Z").workplane().center(0,0).circle(bottom_circle_dia/2).extrude(bottom_circle_height)

# 4. Create four smaller circles near the corners on the top face, extruded up
# Calculate offset from center to place the circles near the corners (leave a wall thickness)
corner_offset_x = (base_length/2 - corner_circle_dia/2 - 0.05)
corner_offset_y = (base_width/2 - corner_circle_dia/2 - 0.05)

corner_positions = [
    ( corner_offset_x,  corner_offset_y),
    (-corner_offset_x,  corner_offset_y),
    (-corner_offset_x, -corner_offset_y),
    ( corner_offset_x, -corner_offset_y)
]

# Fix: Capture the +Z face once (to ensure co-planar selection)
top_face = result.faces("+Z").val()
for (x, y) in corner_positions:
    result = cq.Workplane(obj=top_face).center(x, y).circle(corner_circle_dia / 2).extrude(corner_circle_height)
    # Update the top_face for subsequent features
    top_face = result.faces("+Z").val()

# Export as STL
result.val().exportStl("Const.stl")