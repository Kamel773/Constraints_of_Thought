import cadquery as cq

plate_length = 0.03547
plate_width = 1.27689
plate_height = 0.14188
hole_length = 0.03547
hole_width = 0.5677508
hole_height = 0.094585
holes_padding = 0.047292
hole_center_to_center = hole_width + holes_padding
hole1_y = hole_center_to_center / 2
hole2_y = -hole_center_to_center / 2
y_edge_clearance = (plate_width - (2 * hole_width + holes_padding)) / 2
x_edge_clearance = (plate_length - hole_length) / 2
if y_edge_clearance < 0 or x_edge_clearance < 0:
    raise ValueError("Holes would touch or extend past the plate edges.")
plate = cq.Workplane('XY').box(plate_length, plate_width, plate_height)
result = plate.faces('+Z').workplane()
result = result.pushPoints([(0, hole1_y), (0, hole2_y)])
result = result.rect(hole_length, hole_width).cutBlind(-hole_height)
offset_y = 0.111555
offset_z = -plate_height / 2
result = result.translate((0, offset_y, offset_z))
result.val().exportStl('MCTS_with_Const.stl')