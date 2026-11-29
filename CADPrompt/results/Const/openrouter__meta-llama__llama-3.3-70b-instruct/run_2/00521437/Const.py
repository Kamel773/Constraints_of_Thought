from cadquery import cq

# Step 1: Create a rectangular base plate with specified dimensions
plate = cq.Workplane("XY").rect(0.03547, 1.27689).extrude(0.14188)

# Step 2: Extrude the rectangular base plate to form a thin plate
plate = plate

# Step 3: Sketch two symmetric rectangles for the holes
hole1 = cq.Workplane("XY").rect(0.03547, 0.5677508).extrude(-0.094585)
hole2 = cq.Workplane("XY").rect(0.03547, 0.5677508).extrude(-0.094585)

# Step 4: Position the holes slightly less than half the size of the original rectangle and spaced apart by a padding
hole1 = hole1.translate(((-0.5 * (1.27689 - 0.047292 - 0.5677508)), 0, 0))
hole2 = hole2.translate(((0.5 * (1.27689 - 0.047292 - 0.5677508)), 0, 0))

# Step 5: Extrude the holes negatively to create rectangular holes in the original shape
result = plate.cut(hole1).cut(hole2)

# Step 6: Translate the final part to be centered with an offset in the y-direction and centered in the z-direction
result = result.translate((0, 0.111555, -0.07094))

# Export the result as an STL file
result.val().exportStl("Const.stl")