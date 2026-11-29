import cadquery as cq

# Step 1: Define parameters for the rectangular prism
length = 1.5
width = 0.52105
height = 0.15789

# Step 2: Calculate the semi-circle diameter
semi_circle_diameter = (length / 2) + 2 * 0.067116  # == 1.701232
semi_circle_radius = semi_circle_diameter / 2

# Step 3: Create the base rectangular prism, centered at (0, 0, 0)
prism = (
    cq.Workplane("XY")
    .box(length, width, height, centered=(True, True, False))
)

# Step 4: Create the semi-circular profile for cutting
# The long face is on the X axis (length), so we want to cut into the Y direction (width)
# We'll sketch the semi-circle on the XZ plane, with the flat side aligned with the mid-plane of the long face (Y = width/2)
# The center of the semi-circle arc should be at Y = width/2, X = 0, Z = height/2

# To cut through the center of one long face (the 1.5 x 0.15789 face at Y = width/2)
# We will position the semi-circle so its flat edge is aligned with this face, centered along X and Z

# The extrusion direction is negative Y (into the prism)

# Create the semi-circle profile on the XZ plane at Y = width/2
semi_circle_cut = (
    cq.Workplane("XZ")
    .workplane(offset=width/2)
    .center(0, height/2)  # Center along X, Z
    .moveTo(-semi_circle_radius, 0)
    .threePointArc((0, semi_circle_radius), (semi_circle_radius, 0))
    .lineTo(-semi_circle_radius, 0)  # Close the semi-circle
    .close()
    .extrude(-width)  # Cut through the entire width of the prism
)

# Step 5: Subtract the semi-circular cutout from the prism
result = prism.cut(semi_circle_cut)

# Export the result to an STL file
result.val().exportStl("Const.stl")