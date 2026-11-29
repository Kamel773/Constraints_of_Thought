from cadquery import cq

# Step 1: Create a rectangular base plate with specified dimensions.
width = 0.399631
height = 0.091591
rectangle = cq.Workplane("XY").rect(width, height).extrude(0.1)

# Step 2: Determine the length of the semi-hexagonal section based on the rectangle's dimensions.
semiHexLength = (2/3) * width

# Step 3: Define the dimensions of the semi-hexagonal section.
semiHexWidth = 0.188808
semiHexHeight = 0.091591

# Step 4: Create the semi-hexagonal section and attach it to the longer edge of the rectangle.
semiHex = (
    cq.Workplane("XY")
    .moveTo(0, 0)
    .lineTo(semiHexWidth, 0)
    .lineTo(semiHexWidth + semiHexWidth/2, semiHexHeight)
    .lineTo(semiHexWidth, semiHexHeight)
    .lineTo(0, semiHexHeight)
    .close()
).extrude(0.1)

# Step 5: Combine the rectangle and semi-hexagonal section.
combinedSketch = rectangle.union(semiHex.translate((0, 0)))

# Step 6: Extrude the combined sketch to form the 3D object.
extrusionDepth = 0.133054
result = combinedSketch

# Export the result as an STL file.
result.val().exportStl("Const.stl")