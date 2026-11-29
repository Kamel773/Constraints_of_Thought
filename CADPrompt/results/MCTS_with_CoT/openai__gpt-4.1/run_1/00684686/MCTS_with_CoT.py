import cadquery as cq
plate_length = 0.231564
plate_width = 0.028954
plate_height = 0.926255
result = cq.Workplane("XY").rect(plate_length, plate_width).extrude(plate_height)
hole_length = 0.12897
hole_height = 0.479215
hole_offset = 0.005463
hole_center_y = 0
hole_center_z = hole_offset + hole_height / 2
# Select a single X-min face (front face at x = -plate_length/2)
result = result.faces("<X").workplane(centerOption="CenterOfMass").center(0, hole_center_z - plate_height / 2).rect(hole_height, hole_length).cutThruAll()
result = result.translate((-0.050509, -0.014477, 0.286873))
result.val().exportStl("MCTS_with_CoT.stl")