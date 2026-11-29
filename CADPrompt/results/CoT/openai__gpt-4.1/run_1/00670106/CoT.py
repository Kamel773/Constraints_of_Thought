import cadquery as cq

# Step 1: Define cylinder parameters
diameter = 1.5
height = 0.440903

# Step 2: Create a cylinder along the Z-axis (default)
cyl = cq.Workplane('XY').cylinder(height, diameter/2)

# Step 3: Rotate the cylinder so its axis aligns with the X-axis
cyl = cyl.rotate((0,0,0), (0,1,0), 90)

# Step 4: Export to STL
cyl.val().exportStl('CoT.stl')