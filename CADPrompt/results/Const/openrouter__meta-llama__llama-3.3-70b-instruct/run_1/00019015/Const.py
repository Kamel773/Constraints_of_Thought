from cadquery import Workplane, Assembly, Plane

# Step 1: Create a cylinder with specified dimensions.
height = 0.468766
radius = 1.31858 / 2
cylinder = Workplane("XY").cylinder(radius, height)

# Step 2: Create a rectangular prism with specified dimensions.
length = 1.5
width = 0.1875
prism_height = 0.075
prism = Workplane("XY").rect(length, width).extrude(prism_height)

# Step 3: Position the rectangular prism on top of the cylinder.
prism = prism.translate((0, 0, height))

# Step 4: Combine the cylinder and rectangular prism into a single object.
object = cylinder.union(prism)

# Export the object as an STL file.
object.val().exportStl("Const.stl")