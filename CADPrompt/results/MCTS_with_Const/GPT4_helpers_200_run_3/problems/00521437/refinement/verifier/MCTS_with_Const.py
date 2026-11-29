import cadquery as cq

length = 0.03547
width = 1.27689
height = 0.14188
hole_length = 0.03547
hole_width = 0.5677508
hole_depth = 0.094585
hole_padding = 0.047292
y_offset = 0.111555

usable_width = width - 2 * 1e-5
hole_centroid_y_dist = (hole_width / 2) + (hole_padding / 2)
hole_y_positions = [hole_centroid_y_dist, -hole_centroid_y_dist]

plate = cq.Workplane("XY").box(length, width, height)

plate = plate.faces("+Z").workplane(centerOption="CenterOfBoundBox")
for y in hole_y_positions:
    plate = plate.center(0, y).rect(hole_length, hole_width, centered=True).cutBlind(-hole_depth)

result = plate.translate((0, y_offset, -height / 2))

result.val().exportStl("MCTS_with_Const.stl")