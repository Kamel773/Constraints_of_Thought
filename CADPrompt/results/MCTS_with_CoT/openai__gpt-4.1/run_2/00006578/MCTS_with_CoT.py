import cadquery as cq
length = 1.5
width = 1.02857
height = 0.17143
hole_diameter = 0.095635
inset_length = 0.263507
inset_width = 0.219429
hole_positions = [
    ( length/2 - inset_length,  width/2 - inset_width),  # Top right
    ( length/2 - inset_length, -width/2 + inset_width),  # Bottom right
    (-length/2 + inset_length,  width/2 - inset_width),  # Top left
    (-length/2 + inset_length, -width/2 + inset_width)   # Bottom left
]
result = cq.Workplane("XY").box(length, width, height)
top_face = result.faces(">Z")
for x, y in hole_positions:
    top_face = top_face.workplane(centerOption="CenterOfBoundBox").pushPoints([(x, y)]).hole(hole_diameter)
result = top_face
result.val().exportStl("MCTS_with_CoT.stl")