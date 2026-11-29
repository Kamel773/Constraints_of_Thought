import cadquery as cq
# Revised code per request and feedback.
# Main rectangle parameters
main_length = 1.05
main_width = 0.375
main_height = 0.9
# Groove rectangle parameters (sketched and extruded from sides)
groove_length = 0.6  # Along Y
groove_width = 0.15  # Along X
# The grooves are to be attached to the left and right faces, centered in Y and Z
# Create main body (centered at origin)
main = cq.Workplane('XY').box(main_length, main_width, main_height)
# Calculate positions of grooves:
# Left face is at X = -main_length/2
# Right face is at X = +main_length/2
# For each, the groove rectangle is centered in Y and Z, and extruded outward along X
# The groove rectangles are attached such that their 0.15 width is along X, and 0.6 length along Y, matching the side face orientation
# Left groove (protrude in negative X)
left_groove = (
    cq.Workplane('YZ')
      .workplane(offset=-main_length/2)  # Move to left face
      .center(0, 0)
      .rect(groove_length, groove_width)
      .extrude(-groove_width)
)
# Right groove (protrude in positive X)
right_groove = (
    cq.Workplane('YZ')
      .workplane(offset=main_length/2)  # Move to right face
      .center(0, 0)
      .rect(groove_length, groove_width)
      .extrude(groove_width)
)
# Both grooves need to span the full height of the main rectangle in Z, so extrude is main_height
# However, the sketch is in the YZ plane, so we need to extrude along X (the groove width)
# Now, both grooves need to be as tall as the main rectangle (i.e., span in Z from -main_height/2 to +main_height/2)
# To achieve this, we use the following:
# Instead of extrude, use box at the correct location
# Redefine grooves as boxes to match main_height
left_groove = (
    cq.Workplane('XY')
      .transformed(offset=( -main_length/2 - groove_width/2, 0, 0 ))
      .box(groove_width, groove_length, main_height, centered=(True, True, True))
)
right_groove = (
    cq.Workplane('XY')
      .transformed(offset=( main_length/2 + groove_width/2, 0, 0 ))
      .box(groove_width, groove_length, main_height, centered=(True, True, True))
)
# Union all together
result = main.union(left_groove).union(right_groove)
result.val().exportStl("MCTS_with_Const.stl")
