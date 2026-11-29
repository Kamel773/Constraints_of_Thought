from cadquery import cq

# Step 1: Create a rectangular base plate with specified dimensions.
result = cq.Workplane("XY").rect(0.043025, 0.985934)

# Step 2: Calculate the width of each cut from the side edges.
cut_width = (0.985934 - 0.563939) / 2

# Step 3: Calculate the remaining top edge length after cutting the corners.
top_edge_length = 0.985934 - 1.19693

# Step 4: Cut off the top two corners to form an irregular hexagon.
result = result.fillets({"A": cut_width}).wires().toPending().vertices().fillet(0.01)
result = result.extrude(0.01).faces("<Z").fillet(cut_width).wires().toPending().vertices().fillet(0.01)
result = result.faces(">Z").wires().toPending().vertices().fillet(top_edge_length/2)

# Step 5: Extrude the hexagonal sketch to form the 3D tile.
result = result.extrude(1.39258)

# Export the 3D model as an STL file
result.val().exportStl("Const.stl")