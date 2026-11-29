import cadquery as cq
length = 1.5
width = 1.2
height = 0.15
large_hole_dia = 0.675
small_hole_dia = 0.1968
edge_offset = 0.033
# Calculate x-positions for small holes
half_length = length / 2
small_hole_x = half_length - edge_offset
# Create base prism
result = cq.Workplane('XY').rect(length, width).extrude(height)
# Cut large central hole
result = result.faces('>Z').workplane(centerOption='CenterOfMass').hole(large_hole_dia)
# Cut left small hole
result = result.faces('>Z').workplane(centerOption='CenterOfMass').pushPoints([(-small_hole_x, 0), (small_hole_x, 0)]).hole(small_hole_dia)
result.val().exportStl("MCTS_with_CoT.stl")