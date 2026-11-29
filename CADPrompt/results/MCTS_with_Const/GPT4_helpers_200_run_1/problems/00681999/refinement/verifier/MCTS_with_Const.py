import cadquery as cq

rect_width = 0.75
rect_height = 0.5
extrude_depth = 0.25
cutout_size = 0.25

# Create the main rectangle and extrude
main = cq.Workplane("XY").rect(rect_width, rect_height).extrude(extrude_depth)

# The top edge of the rectangle is at y = +rect_height/2
# The center of the rectangle is at y = 0
# The cutout square's top edge is at y = +rect_height/2
# The bottom edge is at y = 0
# So its center is at y = (rect_height/2 + 0)/2 = rect_height/4
cutout_center_y = rect_height / 4

# Make the square cutout on the front face (XY, at Z=0), at center (0, cutout_center_y)
cut = (
    main.faces("<Z")
    .workplane(centerOption="CenterOfMass")
    .center(0, cutout_center_y)
    .rect(cutout_size, cutout_size)
    .cutBlind(extrude_depth)
)

result = cut
result.val().exportStl("MCTS_with_Const.stl")
