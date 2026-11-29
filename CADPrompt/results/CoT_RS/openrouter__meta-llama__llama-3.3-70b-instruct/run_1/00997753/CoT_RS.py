from cadquery import cq

# Create a new CadQuery assembly
result = cq

# Create a sketch of a square with rounded corners
outer_square = cq.Sketch()
outer_square = outer_square.rect(1.5, 1.5)
outer_square = outer_square.fillet(0.157235, True)

# Extrude the sketch to a height of 0.655147 units
outer_extrude = outer_square.extrude(0.655147)

# Create another sketch of a square with rounded corners on the top surface
inner_square = outer_extrude.faces('>Z').sketch()
inner_square = inner_square.rect(1.44759, 1.44759)
inner_square = inner_square.fillet(0.13103, True)

# Negatively extrude the inner square by 0.655147 units
inner_cut = inner_square.cutBlind(-0.655147)

# Combine the outer extrude and the inner cut to form the mold
mold = outer_extrude.cut(inner_cut)

# Translate the mold vertically by half the height of the extrusion
final_mold = mold.translate((0, 0, 0.655147 / 2))

# Save the final object as an STL file
final_mold.val().exportStl("CoT_RS.stl")