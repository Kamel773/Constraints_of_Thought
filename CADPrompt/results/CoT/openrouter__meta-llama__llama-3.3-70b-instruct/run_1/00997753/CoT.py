from cadquery import cq

cq.Assembly = cq.Part
# Create a new CadQuery assembly
result = cq.Assembly()
# Create a sketch of a square with rounded corners
outer_square = cq.Sketch()
outer_square.rect(1.5, 1.5).fillet(0.157235)
# Extrude the sketch to a height of 0.655147 units
outer_extrude = outer_square.extrude(0.655147)
# Create another sketch of a square with rounded corners on the top surface
inner_square = cq.Sketch()
inner_square.rect(1.44759, 1.44759).fillet(0.13103)
# Negatively extrude the inner square by 0.655147 units
inner_cut = outer_extrude.faces("+Z").workplane().sketch(inner_square).cutBlind(-0.655147)
# Translate the object vertically by half the height of the extrusion
center_mold = inner_cut.translate((0, 0, 0.655147 / 2))
center_mold.val().exportStl("CoT.stl")