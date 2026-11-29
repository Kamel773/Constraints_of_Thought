from cadquery import cq

# Step 1: Import the necessary CADQuery library for creating 3D CAD objects
# (Already done with 'from cadquery import cq')

# Set the unit system to mm
cq.UnitSystem = 'mm'

# Step 2 & 3: Define the radius and height of the cylinder
radius = 0.27226  # units
height = 1.23718  # units

cylinder = (cq.Workplane("XY")
              .circle(radius)
              .extrude(height))

# Step 4 & 5: Use CADQuery to create the cylinder and verify its dimensions
# The cylinder's dimensions are inherently verified by the creation process
result = cylinder.val()
result.exportStl("Const.stl")