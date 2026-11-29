from cadquery import cq

# Step 1: Create a sketch of a circle for the cylinder's base
radius = 0.988192 / 2  # Calculate the radius from the diameter
workplane = cq.Workplane('XY').circle(radius).extrude(0.75)  # Create the cylinder
cylinder = workplane

# Step 3: Create a sketch of a regular octagon for the hole
hole_diameter = 0.79436
hole_radius = hole_diameter / 2
num_sides = 8
hole_workplane = cq.Workplane('XY').polygon(num_sides, hole_radius)

# Step 4 & 5: Center and align the octagon within the cylinder and negatively extrude it
result = cylinder.faces('>Z').workplane().center(0, 0).polygon(num_sides, hole_radius).cutThruAll()

# Export the final solid as an STL file
result.val().exportStl('Const.stl')