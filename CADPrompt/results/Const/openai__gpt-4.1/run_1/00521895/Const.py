import cadquery as cq

# Step 1: Define rectangle base parameters
length = 1.0
width = 0.75
extrusion_height = 0.75

# Step 2: Create the rectangular prism by extruding the rectangle
prism = (
    cq.Workplane("XY")
    .rect(length, width)
    .extrude(extrusion_height)
)

# Step 3: Define hollow cylinder parameters
cylinder_diameter = 0.5
cylinder_radius = cylinder_diameter / 2
cylinder_height = extrusion_height  # 0.75

# Step 4: Position the cylinder so its axis is centered on the prism, base on the bottom face
# The prism is built starting at Z=0, so the base is at Z=0
cylinder = (
    cq.Workplane("XY")
    .center(0, 0)
    .circle(cylinder_radius)
    .extrude(cylinder_height)
)

# Step 5: Subtract the cylinder from the prism to create a hollow cylindrical hole
result = prism.cut(cylinder)

# Export the result
result.val().exportStl("Const.stl")