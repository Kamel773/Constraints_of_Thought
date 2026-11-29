import cadquery as cq

# Dimensions in meters
main_length = 0.036      # X direction (vertical rectangle length)
main_width = 0.0135      # Y direction (vertical rectangle width)
main_height = 0.9        # Z direction (vertical rectangle height)

horiz_length = 0.24      # X direction (horizontal rectangle length)
horiz_width = 0.0135     # Y direction (horizontal rectangle width)
horiz_thick = 0.036      # Z direction (horizontal rectangle thickness/extrude)

# Step 1: Create the main vertical rectangle (extruded)
main_body = (
    cq.Workplane("XY")
    .rect(main_length, main_width)
    .extrude(main_height)
)

# Step 2: Position and create the horizontal rectangle (extruded)
# Place the horizontal rectangle 0.15 m below the top face (centered along Y)
# Since main_body is extruded upwards from Z=0 to Z=main_height
horiz_z = main_height - 0.15 - horiz_thick / 2  # Center of horizontal rect in Z

horizontal = (
    cq.Workplane("XY")
    .workplane(offset=horiz_z)
    .rect(horiz_length, horiz_width)
    .extrude(horiz_thick, both=False)
)

# Step 3: Combine both solids
result = main_body.union(horizontal)

# Export as STL
result.val().exportStl("MCTS_with_Const.stl")
