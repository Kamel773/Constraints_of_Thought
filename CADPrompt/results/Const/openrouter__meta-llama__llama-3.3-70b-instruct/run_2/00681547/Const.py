from cadquery import cq

# Step 1: Create a rectangular base plate with specified dimensions
length = 0.043025
width = 0.985934
rect = cq.Workplane("XY").rect(length, width)

# Step 2: Determine the dimensions for cutting off the top corners
box_height = 1.39258
cut_width = (width - 0.563939) / 2
cut_height = box_height - 1.19693

# Step 3: Cut off the top two corners to form an irregular hexagon
rect = rect.extrude(0.1) # add a small extrusion to create a solid
hexagon = rect.faces("<Z").wires().toPending()
hexagon = hexagon.fetchall()[0]

# Define the cuts
cut1 = cq.Workplane("XY").moveTo(-length/2 + cut_width, width/2).lineTo(length/2 - cut_width, width/2).lineTo(length/2, width/2 - cut_height).lineTo(-length/2, width/2 - cut_height).lineTo(-length/2 + cut_width, width/2).close()

# Perform the cut
hexagon = cq.Workplane("XY").add(hexagon).cut(cq.Workplane("XY").add(cut1))

# Step 4: Extrude the hexagonal sketch to form the 3D tile
extrusion_height = 1.39258
result = hexagon.extrude(extrusion_height)

# Export the result as an STL file
result.val().exportStl("Const.stl")