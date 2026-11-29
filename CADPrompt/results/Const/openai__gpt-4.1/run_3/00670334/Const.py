import cadquery as cq

# Step 1: Define rectangle dimensions
length = 0.75
width = 0.4

# Step 2: Define extrusion height
height = 0.2375

# Step 4: Define hole diameter
hole_diameter = 0.11875

# Step 1: Create the base rectangle sketch on the XY plane, centered at (0, 0)
base = (
    cq.Workplane("XY")
    .rect(length, width, forConstruction=False)
)

# Step 2: Extrude the rectangle to the specified height
solid = base.extrude(height)

# Step 3: Find the center of the top face (since rectangle is centered, it's at (0,0) on XY)
# Step 4 & 5: Add a circular hole at the center and cut through entire height
result = (
    solid.faces("+Z")
    .workplane(centerOption="CenterOfMass")
    .hole(hole_diameter, height)
)

# Export as STL
result.val().exportStl("Const.stl")