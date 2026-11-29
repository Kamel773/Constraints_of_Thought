import cadquery as cq

# Step 1: Define rectangle for base face with specified dimensions
length = 1.0
width = 0.75
height = 0.75

# Create base rectangle sketch
base = cq.Workplane("XY").rect(length, width)

# Step 2: Extrude the rectangle upward to create the prism
prism = base.extrude(height)

# Step 3: Create cylinder with diameter 0.5 units and height matching the prism
cylinder_diameter = 0.5
cylinder_height = height
cylinder_radius = cylinder_diameter / 2.0

# Step 4: Position cylinder at the center of the rectangular prism
# The default extrusion is from the current XY origin upward, so it aligns with the prism
cylinder = (
    cq.Workplane("XY")
    .circle(cylinder_radius)
    .extrude(cylinder_height)
)

# Step 5: Subtract cylinder from prism to make it hollow
result = prism.cut(cylinder)

# Export the resulting solid
result.val().exportStl("Const.stl")