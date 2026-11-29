import cadquery as cq

# Main rectangle
main_length = 1.05
main_width = 0.375
main_height = 0.9

# Groove rectangle dimensions
groove_length = 0.6
groove_width = 0.15
groove_height = 0.9

# Create the main rectangle
result = (
    cq.Workplane("XY")
    .rect(main_length, main_width)
    .extrude(main_height)
)

# Left side groove position (centered in Z)
left_x = -main_length / 2
left_y = 0
left_offset_x = left_x - groove_length / 2

result = (
    result.union(
        cq.Workplane("XY")
        .workplane(offset=0)
        .center(left_offset_x, left_y)
        .rect(groove_length, groove_width)
        .extrude(-groove_height) # Negative direction for outward protrusion
    )
)

# Right side groove position
right_x = main_length / 2
right_y = 0
right_offset_x = right_x + groove_length / 2

result = (
    result.union(
        cq.Workplane("XY")
        .workplane(offset=0)
        .center(right_offset_x, right_y)
        .rect(groove_length, groove_width)
        .extrude(-groove_height) # Negative direction for outward protrusion
    )
)

# Export as STL
result.val().exportStl("ToT.stl")