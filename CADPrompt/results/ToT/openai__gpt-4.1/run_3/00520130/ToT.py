import cadquery as cq

# Main rectangle
main_length = 1.05
main_width = 0.375
main_height = 0.9

# Groove rectangle
groove_length = 0.6
groove_width = 0.15
groove_height = 0.9

# Create the main rectangle
main = (
    cq.Workplane("XY")
    .rect(main_length, main_width)
    .extrude(main_height)
)

# Left groove position
left_x = -main_length/2  # left edge of main rectangle
left_groove_center_x = left_x - groove_length/2  # center of left groove

left_groove = (
    cq.Workplane("XY")
    .workplane(offset=0)
    .center(left_groove_center_x, 0)
    .rect(groove_length, groove_width)
    .extrude(-groove_height)
)

# Right groove position
right_x = main_length/2  # right edge of main rectangle
right_groove_center_x = right_x + groove_length/2  # center of right groove

right_groove = (
    cq.Workplane("XY")
    .workplane(offset=0)
    .center(right_groove_center_x, 0)
    .rect(groove_length, groove_width)
    .extrude(-groove_height)
)

# Combine all parts
result = main.union(left_groove).union(right_groove)

# Export
result.val().exportStl("ToT.stl")