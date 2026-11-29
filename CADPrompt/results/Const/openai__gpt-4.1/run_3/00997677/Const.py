import cadquery as cq

# Step 1: Define dimensions for the base
base_length = 1.5
base_width = 0.75
base_thickness = 0.034954

# Step 3: Define dimensions for the columns
column_length = 0.35911
column_width = 0.581568
column_height = 0.699153
margin = 0.055864

# Step 1 & 2: Create the base plate
base = (
    cq.Workplane('XY')
    .rect(base_length, base_width)
    .extrude(base_thickness)
)

# Step 4: Position the first column at one end (min X), centered in Y
col1_x = -base_length/2 + margin + column_length/2
col1_y = 0  # Centered in Y

column1 = (
    cq.Workplane('XY')
    .center(col1_x, col1_y)
    .rect(column_length, column_width)
    .extrude(column_height)
)

# Step 5: Position the second column at the opposite end (max X), centered in Y
col2_x = base_length/2 - margin - column_length/2
col2_y = 0

column2 = (
    cq.Workplane('XY')
    .center(col2_x, col2_y)
    .rect(column_length, column_width)
    .extrude(column_height)
)

# Step 6: Combine base and columns
assembly = base.union(column1).union(column2)

# Step 7: Translate so the base of the columns is flush with the bottom of the base plate
# The columns were extruded from z=0 upward; base is from z=0 to z=base_thickness
# Columns' bases are at z=0, so we need to lower whole assembly by base_thickness
final_object = assembly.translate((0, 0, -base_thickness))

# Export as STL
final_object.val().exportStl("Const.stl")