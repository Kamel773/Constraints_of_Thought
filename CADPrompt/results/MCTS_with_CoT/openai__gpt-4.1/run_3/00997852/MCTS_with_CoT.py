import cadquery as cq
base_length = 1.5
base_width = 0.153061
base_height = 0.918367
upper_length = 1.43878
upper_width = 0.841837
upper_height = 0.229592
result = cq.Workplane('XY').box(base_length, base_width, base_height)
top_face = result.faces('>Z')
upper_tier = top_face.workplane(centerOption='CenterOfMass').center(0, 0).rect(upper_length, upper_width).extrude(upper_height)
final = result.union(upper_tier)
final.val().exportStl("MCTS_with_CoT.stl")