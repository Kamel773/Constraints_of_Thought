import cadquery as cq

# Parameters
base_diameter = 0.567213
base_height = 0.5625
small_diameter = 0.266022
small_height = 0.1875

# Step 1: Sketch base circle
base = cq.Workplane("XY").circle(base_diameter / 2)

# Step 2: Extrude base circle to create main cylinder
main_cylinder = base.extrude(base_height)

# Step 3: On top face, sketch smaller concentric circle
# Select the top face of the main cylinder
small_circle = main_cylinder.faces("+Z").workplane().circle(small_diameter / 2)

# Step 4: Extrude the smaller circle to create the upper tier cylinder
result = small_circle.extrude(small_height)

# Export to STL
result.val().exportStl("Const.stl")