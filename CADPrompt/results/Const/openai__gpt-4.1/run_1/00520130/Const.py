import cadquery as cq

# Main rectangle dimensions
main_length = 1.05
main_width = 0.375
main_height = 0.9

groove_length = 0.6
groove_width = 0.15
groove_height = main_height

# Create the main rectangle solid
main_rect = (
    cq.Workplane("XY")
    .rect(main_length, main_width)
    .extrude(main_height)
)

# --- Groove 1: Attach to left (-X) face ---
# Find the left face (min X)
left_face = main_rect.faces("<X")

# Center the groove in Y on the left face
# The left face's center is at (-main_length/2, 0, main_height/2)
# We'll build the groove rectangle sketch on this face
main_rect = (
    main_rect
    .faces("<X")
    .workplane(centerOption="CenterOfBoundBox")
    .center(0, 0)  # Already centered in Y
    .rect(groove_width, groove_length)  # rect(width in face X direction, length in face Y direction)
    .extrude(-groove_height)
)

# --- Groove 2: Attach to right (+X) face ---
# The right face's center is at (+main_length/2, 0, main_height/2)
main_rect = (
    main_rect
    .faces(">X")
    .workplane(centerOption="CenterOfBoundBox")
    .center(0, 0)
    .rect(groove_width, groove_length)
    .extrude(groove_height)
)

# Export the result as STL
main_rect.val().exportStl("Const.stl")