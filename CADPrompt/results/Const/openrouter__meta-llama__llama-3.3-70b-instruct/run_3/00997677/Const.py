from cadquery import cq

# Step 1: Create a rectangular base plate with specified dimensions.
base_rectangle = cq.Workplane("XY").rect(1.5, 0.75)

# Step 2: Extrude the base rectangle to form the base of the inverted table.
base = base_rectangle.extrude(0.034954)

# Step 3: Create smaller rectangles for the columns with specified dimensions.
smaller_rectangle = cq.Workplane("XY").rect(0.35911, 0.581568)

# Step 4: Place the smaller rectangles symmetrically at each end of the larger rectangle with a specified margin.
margin = 0.055864
offset1 = (1.5 - 0.35911) / 2 - margin
offset2 = (1.5 - 0.35911) / 2 + 0.35911 + margin

# Create the columns by calling the center and extrude methods on the smaller_rectangle object.
column1 = smaller_rectangle.center(offset1, 0).extrude(0.699153 + 0.034954)
column2 = smaller_rectangle.center(offset2, 0).extrude(0.699153 + 0.034954)

# Step 5: Extrude the smaller rectangles to create the rectangular columns.
columns = column1.union(column2)

# Step 6: Combine the base and the columns.
assembly = base.union(columns)

# The assembly is already aligned properly, so no need for translation.
final_assembly = assembly

# Export the final assembly as an STL file.
final_assembly.val().exportStl("Const.stl")