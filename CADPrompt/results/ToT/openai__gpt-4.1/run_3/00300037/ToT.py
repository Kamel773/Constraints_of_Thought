import cadquery as cq

# Parameters
u_length = 0.75
u_width = 0.199115
u_thickness = 0.165929
square_width = 0.126106
square_height = 0.225664
overlap = 0.02  # Amount by which squares overlap the U corners

# 1. Make U-shaped body (make a rectangle, cut out central bottom slot)
result = (
    cq.Workplane("XY")
    # Outer rectangle
    .rect(u_length, u_width)
    .extrude(u_thickness)
)

# U slot: slot is in the middle, open at the bottom, leaves 'legs' at left and right
leg_width = square_width + overlap  # Thickness at ends, to match where squares will overlap
slot_length = u_length - 2 * leg_width
slot_height = u_width - overlap  # Open up to the bottom but leave a small overlap

# Cut U slot from the body (slot is open at the bottom)
slot_center_x = 0  # Centered
slot_center_y = (u_width / 2) - (slot_height / 2)  # Slot is towards the bottom
result = (
    result.faces("<Z")
    .workplane()
    .center(slot_center_x, slot_center_y - (u_width / 2))
    .rect(slot_length, slot_height)
    .cutBlind(u_thickness)
)

# 2. Create two squares at bottom left and bottom right corners, slightly overlapping
# Left square
left_square_x = -u_length / 2 + (square_width / 2) - overlap/2
left_square_y = -u_width / 2 + (square_height / 2) - overlap/2

left_sq = (
    cq.Workplane("XY")
    .center(left_square_x, left_square_y)
    .rect(square_width, square_height)
    .extrude(u_thickness)
)

# Right square
right_square_x = u_length / 2 - (square_width / 2) + overlap/2
right_square_y = -u_width / 2 + (square_height / 2) - overlap/2

right_sq = (
    cq.Workplane("XY")
    .center(right_square_x, right_square_y)
    .rect(square_width, square_height)
    .extrude(u_thickness)
)

# 3. Combine all parts
final = result.union(left_sq).union(right_sq)

# 4. Export
final.val().exportStl("ToT.stl")