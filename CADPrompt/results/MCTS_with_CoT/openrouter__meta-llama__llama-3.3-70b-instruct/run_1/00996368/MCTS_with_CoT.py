import cadquery as cq
# Create a sketch of a rectangle with dimensions 0.399631 units in width and 0.091591 units in height.
rect = cq.Workplane('XY').rect(0.399631, 0.091591)
# Attach a semi-hexagonal section to the longer edge of the rectangle, spanning 2/3rd of its length with a maximum width of 0.188808 units.
semi_hex = (cq.Workplane('XY').moveTo(0, 0).lineTo(0.188808, 0).lineTo(0.188808/2, 0.0860604).lineTo(0, 0.0860604).close()).extrude(0.26671933)
combined = rect.union(semi_hex)
# Extrude the combined sketch of the rectangle and semi-hexagonal section by 0.133054 units to form the 3D object.
result = combined.extrude(0.133054)
result.val().exportStl("MCTS_with_CoT.stl")