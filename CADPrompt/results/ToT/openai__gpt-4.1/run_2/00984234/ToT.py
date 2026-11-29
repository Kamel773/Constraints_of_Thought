import cadquery as cq

# Dimensions
total_length = 0.982759
rect_width = 0.124138
cut_length = 0.444828
extrude_height = 0.827586
height_offset = 0.077586

# Start a new workplane at the origin
wp = cq.Workplane("XY")

# Draw the main rectangle
main_rect = wp.rect(total_length, rect_width)

# Cut out left bottom corner
main_rect = main_rect.rect(cut_length, rect_width).translate((-(total_length/2 - cut_length/2), -(0)))

# Cut out right bottom corner
main_rect = main_rect.rect(cut_length, rect_width).translate(((total_length/2 - cut_length/2), -(0)))

# Combine the main rectangle and the two cutouts as a single sketch
# Instead, let's use a more robust approach: build the main rectangle, then cut two cutouts
base = (
    cq.Workplane("XY")
    .rect(total_length, rect_width)
    .extrude(extrude_height)
)

# Cut left bottom corner
base = base.cut(
    cq.Workplane("XY")
    .moveTo(-(total_length/2), -(rect_width/2))
    .rect(cut_length, rect_width)
    .extrude(extrude_height)
)

# Cut right bottom corner
base = base.cut(
    cq.Workplane("XY")
    .moveTo((total_length/2 - cut_length), -(rect_width/2))
    .rect(cut_length, rect_width)
    .extrude(extrude_height)
)

# Center the object in Y, shift in Z
final_obj = base.translate((0, 0, height_offset))

# Export to STL
final_obj.val().exportStl("ToT.stl")