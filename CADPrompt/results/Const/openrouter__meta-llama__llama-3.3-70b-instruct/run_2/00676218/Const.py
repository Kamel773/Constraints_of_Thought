from cadquery import cq

# Step 1: Create a sketch of the larger square
width_larger = 1.5
height_larger = 1.5
larger_square = cq.Workplane("XY").rect(width_larger, height_larger)

# Step 2: Extrude the larger square to create the base of the object
height_base = 0.023438
base = larger_square.extrude(height_base)

# Step 3: Calculate the dimensions of the smaller square
margin = 0.05625
width_smaller = width_larger - 2 * margin
height_smaller = height_larger - 2 * margin

# Step 4: Create a sketch of the smaller square centered at the same position as the larger square
smaller_square = cq.Workplane("XY").rect(width_smaller, height_smaller)

# Step 5: Extrude the smaller square to create the top of the object
height_top = 0.023438
top = smaller_square.extrude(height_top)

# Step 6: Combine the two extruded squares to form the final object
combined_object = base.union(top.translate(cq.Vector(0, 0, height_base)))

# Export the final object as an STL file
combined_object.val().exportStl("Const.stl")