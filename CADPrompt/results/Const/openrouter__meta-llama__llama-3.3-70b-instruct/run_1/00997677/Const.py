from cadquery import cq

# Step 1: Create a rectangular base plate with specified dimensions
base_length = 1.5
base_width = 0.75
base_height = 0.034954
base_rect = cq.Workplane("XY").rect(base_length, base_width)

# Step 2: Extrude the base rectangle to form the base of the inverted table
extruded_base = base_rect.extrude(base_height)

# Step 3: Create smaller rectangles for the columns with specified dimensions
column_length = 0.35911
column_width = 0.581568
margin = 0.055864
smaller_rect1 = cq.Workplane("XY").rect(column_length, column_width).translate([(base_length - column_length) / 2 - margin, (base_width - column_width) / 2 - margin, 0])
smaller_rect2 = cq.Workplane("XY").rect(column_length, column_width).translate([-(base_length - column_length) / 2 + margin, (base_width - column_width) / 2 - margin, 0])

# Step 4 & 5: Place the smaller rectangles symmetrically and extrude them to create the rectangular columns
extruded_columns1 = smaller_rect1.extrude(0.699153)
extruded_columns2 = smaller_rect2.extrude(0.699153)
extruded_columns = extruded_columns1.union(extruded_columns2)

# Step 6: Combine the base and columns, then translate the entire assembly so that the base of the columns aligns with the bottom of the base rectangle
column_height = 0.699153
assembly = extruded_base.union(extruded_columns)
translated_assembly = assembly.translate([0, 0, -base_height])

# Export the final assembly as an STL file
translated_assembly.val().exportStl("Const.stl")