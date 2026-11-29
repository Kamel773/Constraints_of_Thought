import cadquery as cq

# Step 1: Base rectangle
length = 1.5
width = 0.55102
height = 0.08347

base = cq.Workplane("XY").rect(length, width).extrude(height)

# Step 2: Squares' parameters
right_sq_size = 0.438776
right_sq_height = 0.280162

left_sq_size = 0.331633
left_sq_height = 0.127551

# Step 3: Positioning
# Rectangle center at (0,0), so edges are at +/-length/2, +/-width/2
# Place right square so its left edge touches rectangle's right edge
right_sq_x = (length/2) + (right_sq_size/2)
right_sq_y = 0
right_sq_z = 0  # Place on the same base as the rectangle

right_sq = (
    cq.Workplane("XY")
    .center(right_sq_x, right_sq_y)
    .rect(right_sq_size, right_sq_size)
    .extrude(right_sq_height)
)

# Place left square so its right edge touches rectangle's left edge
left_sq_x = -(length/2) - (left_sq_size/2)
left_sq_y = 0
left_sq_z = 0

left_sq = (
    cq.Workplane("XY")
    .center(left_sq_x, left_sq_y)
    .rect(left_sq_size, left_sq_size)
    .extrude(left_sq_height)
)

# Step 4: Combine all parts
result = base.union(right_sq).union(left_sq)

# Step 5: Export
result.val().exportStl("CoT_RS.stl")
