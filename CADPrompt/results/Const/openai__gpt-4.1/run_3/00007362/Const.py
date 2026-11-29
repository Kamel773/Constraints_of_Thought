import cadquery as cq

# Step 1: Define the dimensions for the rectangular prism
length = 0.75      # Length along X axis
width = 0.06429    # Width along Y axis
height = 0.03929   # Height along Z axis

# Step 2: Create the rectangular prism with the defined dimensions
# Step 3: Position the center of the prism at the origin (default for CadQuery extrude)
prism = (
    cq.Workplane("XY")
    .rect(length, width, centered=True)
    .extrude(height / 2, both=True)
)

# Export the solid as STL
prism.val().exportStl("Const.stl")